#!/usr/bin/env python3
"""Compare two experimental grips in the human 26S proteasome."""

# Third-party modules
import numpy
import scipy.spatial.distance

# Local modules
import protein_animator.cli
import protein_animator.landmarks as landmarks
import protein_animator.study as study
import protein_animator.study_delivery as study_delivery


ALPHA_RINGS = frozenset('GHIJKLMghijklm')
BETA_RINGS = frozenset('NOPQRSTnopqrst')
CUTAWAY_ORIGIN = numpy.array([261.8935022, 229.7747730, 201.4196032])
# In the deposited 6MSG frame, columns are right, up and toward the viewer.
CUTAWAY_BASIS = numpy.array([
	[-0.0553864, 0.9880841, 0.1436039],
	[-0.4093216, 0.1087139, -0.9058902],
	[-0.9107075, -0.1089542, 0.3984229],
])
CUTAWAY_MIN = [-25, -53, -26]
CUTAWAY_MAX = [32, 45, numpy.inf]
PEPTIDE = '#A02C68'
MOTOR = '#456F7B'
CORE = '#536988'
LID = '#A4B9BA'
HINGE = '#7C8BA7'
OMIT = {'selector': {}, 'omit': True}
RING_ATOMS = frozenset(('CG', 'CD1', 'CD2', 'CE1', 'CE2', 'CZ', 'OH'))
# Author chain: subunit, central residue, motif, color.
LOOPS = {
	'A': ('Rpt1', 249, ('LYS', 'TYR', 'VAL'), '#BF6320'),
	'B': ('Rpt2', 259, ('LYS', 'TYR', 'LEU'), '#2F62AD'),
	'D': ('Rpt3', 239, ('LYS', 'TYR', 'LEU'), HINGE),
	'E': ('Rpt4', 207, ('LYS', 'TYR', 'ILE'), '#13816F'),
	'F': ('Rpt5', 260, ('MET', 'PHE', 'ILE'), HINGE),
	'C': ('Rpt6', 223, ('LYS', 'PHE', 'ILE'), HINGE),
}


#============================================
def is_polymer(atom: landmarks.Atom) -> bool:
	"""Require an atom with a numeric label sequence position in a polymer entity."""
	return atom.polymer and atom.position is not None


#============================================
def is_beta_anchor(atom: landmarks.Atom) -> bool:
	"""Use both beta rings, outside the mobile alpha gate."""
	return is_polymer(atom) and atom.chain in BETA_RINGS and atom.name == 'CA'


#============================================
def register(reference: landmarks.Atoms, mobile: landmarks.Atoms) -> tuple[landmarks.Atoms, dict]:
	"""Bring the mobile 20S core into the reference frame by one proper rigid motion."""
	fixed, moving = reference.select(is_beta_anchor).match(mobile.select(is_beta_anchor),
		lambda atom: (*atom.residue, atom.name))
	fit = landmarks.fit(mobile, moving_anchors=moving, fixed_anchors=fixed)
	evidence = {
		'fixed': '6MSG', 'moving': '6MSK', 'beta_ring_author_chains': sorted(BETA_RINGS),
		'match': 'C-alpha with identical author chain, residue number, insertion and component',
		'anchors': len(fixed.atoms), 'rmsd_angstrom': fit.rmsd,
		'determinant': float(numpy.linalg.det(fit.rotation)),
		'rotation_row_vector': fit.rotation.tolist(), 'translation_angstrom': fit.translation.tolist(),
	}
	return fit.atoms, evidence


#============================================
def is_protected(atom: landmarks.Atom) -> bool:
	"""Spare the entire measured peptide and the six complete nine-residue pore loops."""
	return is_polymer(atom) and (atom.chain == 'v' or (
		atom.chain in LOOPS and abs(atom.number - LOOPS[atom.chain][1]) <= 4))


#============================================
def cutaway(atoms: landmarks.Atoms) -> tuple[landmarks.Atoms, landmarks.Atoms, dict]:
	"""Open a single side window and draw the remaining scaffold with C-alpha beads."""
	protected_indices = [index for index, atom in enumerate(atoms.atoms) if is_protected(atom)]
	context_indices = [index for index, atom in enumerate(atoms.atoms)
		if is_polymer(atom) and atom.chain != 'u' and atom.name == 'CA' and not is_protected(atom)]
	context = (atoms.xyz[context_indices] - CUTAWAY_ORIGIN) @ CUTAWAY_BASIS
	clipped = numpy.all((context >= CUTAWAY_MIN) & (context <= CUTAWAY_MAX), axis=1)
	selected = [index for index, hidden in zip(context_indices, clipped, strict=True) if not hidden]
	main = atoms.take(sorted(protected_indices + selected))
	inset = atoms.take(protected_indices)
	evidence = {'main_atoms': len(main.atoms), 'close_up_atoms': len(inset.atoms),
		'cutaway_hidden_context_ca': int(clipped.sum())}
	return main, inset, evidence


#============================================
def substrate(atoms: landmarks.Atoms, label: str, count: int) -> landmarks.Atoms:
	"""Verify the unknown-sequence heavy-atom trace using its case-sensitive identity."""
	peptide = atoms.select(lambda atom: is_polymer(atom) and atom.chain == 'v')
	coordinates = {(atom.position, atom.name) for atom in peptide.atoms}
	expected = {(number, name) for number in range(1, count + 1)
		for name in ('N', 'CA', 'C', 'O', 'CB')}
	if len(peptide.atoms) != len(expected) or coordinates != expected or any(
		atom.label != label or atom.component != 'UNK' or atom.number != atom.position
		for atom in peptide.atoms
	):
		raise ValueError(f'Unexpected substrate trace in {atoms.source.name}')
	return peptide


#============================================
def proximity(first: landmarks.Atoms, second: landmarks.Atoms) -> float:
	"""Measure the shortest distance between deposited heavy atoms in two selections."""
	distance = float(scipy.spatial.distance.cdist(first.xyz, second.xyz).min())
	return distance


#============================================
def loop_landmarks(inset: landmarks.Atoms, peptide: landmarks.Atoms) -> tuple[dict, dict]:
	"""Check the preserved loop windows and locate their exposed aromatic tips."""
	measurements = {}
	tips = {}
	for chain, (name, number, motif, _) in LOOPS.items():
		window = inset.select(lambda atom: atom.chain == chain)
		if {atom.number for atom in window.atoms if atom.name == 'CA'} != set(range(number - 4, number + 5)):
			raise ValueError(f'Incomplete {name} pore-loop window in {inset.source.name}')
		selected = window.select(lambda atom: abs(atom.number - number) <= 1)
		components = tuple(atom.component for atom in selected.atoms if atom.name == 'CA')
		if components != motif:
			raise ValueError(f'Unexpected {name} pore-loop motif in {inset.source.name}')
		ring = selected.select(lambda atom: atom.number == number and atom.name in RING_ATOMS)
		ring_names = RING_ATOMS if motif[1] == 'TYR' else RING_ATOMS - {'OH'}
		if {atom.name for atom in ring.atoms} != ring_names:
			raise ValueError(f'Incomplete {name} aromatic side chain in {inset.source.name}')
		tips[chain] = ring.xyz[(ring.xyz @ CUTAWAY_BASIS[:, 2]).argmax()]
		measurements[name] = {
			'author_chain': chain, 'author_window': [number - 4, number + 4],
			'label_chain': selected.atoms[0].label, 'label_motif': sorted({
				atom.position for atom in selected.atoms}), 'motif': list(motif),
			'minimum_substrate_distance_angstrom': proximity(selected, peptide),
		}
	return measurements, tips


#============================================
def ubiquitin_tag(_project: study.Project, size: tuple[int, int]) -> str:
	"""Draw a separate symbolic ubiquitin tag in the spare space beside the core."""
	width, height = size
	fragment = f'<g transform="translate({width - 252} {height - 161})">'
	fragment += ('<rect x="0" y="0" width="207" height="105" rx="15" fill="#FFFBED" '
		'fill-opacity=".95" stroke="#BE9551" stroke-width="1.5"/>'
		'<path d="M18 51 C10 44 14 34 23 31 C25 20 40 19 46 28 C57 24 65 32 62 41 '
		'C71 50 64 60 55 61 C54 69 43 72 36 66 C27 68 20 62 18 51 Z" '
		'fill="#E7B456" stroke="#87601E" stroke-width="2"/>'
		'<path d="M24 40 C28 31 35 32 41 39 S54 47 57 39 M27 53 C34 45 42 50 51 58" '
		'fill="none" stroke="#AA7729" stroke-width="2" stroke-linecap="round"/>'
		'<g font-family="Atkinson Hyperlegible Next, sans-serif" fill="#613F12">'
		'<text x="75" y="48" font-size="19" font-weight="bold">Ubiquitin tag</text>'
		'<text x="75" y="70" font-size="16">Schematic</text></g></g>')
	return fragment


#============================================
def pore_rules(chains: tuple[str, ...]) -> list[dict]:
	"""Emphasize the peptide and keep each of the six pore loops visible."""
	rules = [study.paint(PEPTIDE, 2.02, chain='v', atom_name='CA'),
		study.paint(PEPTIDE, 1.16, chain='v')]
	for chain in chains:
		_, number, _, color = LOOPS[chain]
		rules.extend((study.paint(color, 1.54, chain=chain, start=number - 1, end=number + 1),
			study.paint(color, 1.5, chain=chain, start=number - 4, end=number + 4, atom_name='CA'),
			study.paint(color, 1.05, chain=chain, start=number - 4, end=number + 4)))
	return rules


#============================================
def main_panel(atoms: landmarks.Atoms, peptide: landmarks.Atoms, rules: list[dict]) -> study.Panel:
	"""Place the registered core, exposed motor, threaded substrate and separate tag card."""
	scaffold = [study.paint('#758BA6', 3.4, chain=chain) for chain in sorted(ALPHA_RINGS)]
	scaffold += [study.paint(CORE, 3.4, chain=chain) for chain in sorted(BETA_RINGS)]
	scaffold += [study.paint(MOTOR, 3.1, chain=chain) for chain in LOOPS]
	scaffold.append(study.paint(LID, 3.0, kind='polymer'))
	peptide_ca = peptide.select(lambda atom: atom.name == 'CA')
	peptide_top = peptide_ca.xyz[((peptide_ca.xyz - CUTAWAY_ORIGIN) @ CUTAWAY_BASIS[:, 1]).argmax()]
	core_surface = atoms.select(lambda atom: atom.chain in BETA_RINGS and atom.name == 'CA')
	core_tip = core_surface.xyz[(core_surface.xyz @ CUTAWAY_BASIS[:, 0]).argmin()]
	# Rpt6 Phe317 projects into the exposed ATPase body in both cutaways.
	motor_tip = atoms.point(lambda atom: atom.chain == 'C' and atom.number == 317
		and atom.component == 'PHE' and atom.name == 'CA')
	pins = (
		study.Pin('Threaded substrate', peptide_top, (.20, .31), PEPTIDE),
		study.Pin('ATPase motor', motor_tip, (.86, .45), MOTOR),
		study.Pin('20S core', core_tip, (.22, .69), CORE),
	)
	return study.Panel(atoms, [*rules, *scaffold, OMIT], pins=pins,
		focus=rules, wash=.28, backdrop=ubiquitin_tag)


#============================================
def inset_panel(atoms: landmarks.Atoms, tips: dict, rules: list[dict]) -> study.Panel:
	"""Compare the same six pore loops without occluding scaffold atoms."""
	positions = {'A': (.31, .27), 'B': (.83, .40), 'E': (.15, .58)}
	pins = tuple(study.Pin(LOOPS[chain][0], tips[chain], at, LOOPS[chain][3])
		for chain, at in positions.items())
	focus = pore_rules(tuple(positions))
	panel = study.Panel(atoms, [*rules, OMIT], pins=pins, focus=focus, wash=.16)
	return panel


#============================================
def make_state(atoms: landmarks.Atoms, index: int, rules: list[dict]) -> tuple[study.State, dict]:
	"""Prepare a discrete registered hold and record measured loop-to-peptide distances."""
	label, length = (('T', 24), ('S', 36))[index]
	peptide = substrate(atoms, label, length)
	main, inset, selection = cutaway(atoms)
	measurements, tips = loop_landmarks(inset, peptide)
	distances = {name: values['minimum_substrate_distance_angstrom']
		for name, values in measurements.items()}
	metadata = (
		('Initiating translocation', '6MSG \u00b7 E_C1 \u00b7 cutaway',
			'Rpt4 grips the substrate while Rpt1 and Rpt2 sit farther away.',
			f"Closest loop atoms \u00b7 Rpt4 {distances['Rpt4']:.1f} \u00c5"),
		('Processive translocation', '6MSK \u00b7 E_D2 \u00b7 cutaway',
			'Rpt1 and Rpt2 grip the substrate with Rpt4 farther away.',
			f"Closest loop atoms \u00b7 Rpt1 {distances['Rpt1']:.1f} \u00c5 \u00b7 "
			f"Rpt2 {distances['Rpt2']:.1f} \u00c5"),
	)
	state = study.State(*metadata[index], main_panel(main, peptide, rules),
		inset_panel(inset, tips, rules))
	evidence = {
		'file': atoms.source.name, 'sha256': atoms.digest, 'substrate_author_chain': 'v',
		'substrate_label_chain': label, 'substrate_unknown_residues': length,
		'selection_counts': selection, 'pore_1_loops': measurements,
	}
	return state, evidence


#============================================
def lesson() -> study.Study:
	"""Build two measured grips in one side view of a beta-core registered proteasome."""
	reference = landmarks.read('6MSG')
	aligned, fit = register(reference, landmarks.read('6MSK'))
	rules = pore_rules(tuple(LOOPS))
	first, first_record = make_state(reference, 0, rules)
	second, second_record = make_state(aligned, 1, rules)
	tag = reference.select(lambda atom: is_polymer(atom) and atom.chain == 'u')
	if len({atom.position for atom in tag.atoms}) != 76 or any(atom.chain == 'u' for atom in aligned.atoms):
		raise ValueError('Unexpected deposited ubiquitin selection')
	first_record['ubiquitin_substrate_minimum_distance_angstrom'] = proximity(
		tag, substrate(reference, 'T', 24))
	first_record.update(deposit='https://www.rcsb.org/structure/6MSG', emdb='EMD-9219',
		resolution_angstrom=3.5, core_gate='closed', engaged=['Rpt3', 'Rpt4', 'Rpt5', 'Rpt6'])
	second_record.update(deposit='https://www.rcsb.org/structure/6MSK', emdb='EMD-9222',
		resolution_angstrom=3.2, core_gate='open', engaged=['Rpt1', 'Rpt2', 'Rpt3', 'Rpt5', 'Rpt6'])
	camera = study.angles(tuple(CUTAWAY_BASIS[:, 2]), tuple(CUTAWAY_BASIS[:, 1]))
	evidence = {
		'primary_reference': 'https://doi.org/10.1038/s41586-018-0736-4 (Fig. 2c)',
		'assembly': 'Assembly 1 is the deposited identity assembly. One 19S cap and the 20S core.',
		'inputs': [first_record, second_record], 'registration': fit,
		'cutaway': {'origin_in_6msg': CUTAWAY_ORIGIN.tolist(),
			'basis_right_up_viewer_columns': CUTAWAY_BASIS.tolist(),
			'context_hidden_x_y_depth_angstrom': [[-25, 32], [-53, 45], [-26, None]],
			'display': 'Orthographic side view and magnified close-up of the same protected atoms.'},
		'omissions': {
			'main': 'Non-C-alpha context and foreground scaffold in the side window. The peptide and '
				'all six nine-residue pore-loop windows retain their deposited heavy atoms.',
			'close_up': 'All scaffold outside the six pore loops and substrate.',
			'both': 'Hydrogens, zero-occupancy atoms, nucleotide and ion ligands, and deposited ubiquitin. '
				'Unmodeled atoms and residues are left missing.',
		},
		'interpretation': {
			'states': 'Two nonconsecutive cryo-EM classes, E_C1 and E_D2. E_C2 and E_D1 are skipped. '
				'A cut compares the grip geometries without inferring step length, kinetics, or degradation.',
			'peptide': 'Unknown-sequence trace of engineered yeast Sic1-PY. Residue numbers identify sites '
				'within each model. Distances are minimum three-residue motif to substrate heavy atom '
				'proximities, including generic CB sites. Engagements follow Fig. 2c.',
			'tag': 'Separate illustrative tag card. Ubiquitin is modeled next to Rpn11 outside the 6MSG '
				'pore, with no observed isopeptide linkage to the substrate. Ubiquitin is unmodeled in 6MSK.',
		},
	}
	result = study.Study('proteasome', 'A proteasome changes its grip',
		'What do the pore loops grip, the ubiquitin tag or the protein it marks?',
		'Inside the ATPase pore', camera, (first, second), evidence)
	return result


#============================================
def main() -> None:
	"""Render and encode the complete proteasome comparison."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
