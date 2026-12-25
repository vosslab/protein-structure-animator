#!/usr/bin/env python3
"""Compare operator-bound and IPTG-bound LacI with fixed cameras."""

# PIP3 modules
import numpy

# Local modules
import protein_animator.cli
import protein_animator.study as study
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


# Core secondary structures mapped to the author numbering in both deposits.
C_CORE = ((164, 175), (182, 185), (192, 205), (214, 217), (222, 233), (240, 244),
	(247, 259), (269, 274), (279, 281), (287, 290), (322, 324))
N_CORE = ((63, 68), (74, 90), (92, 98), (104, 116), (121, 124), (131, 137),
	(145, 149), (158, 161), (293, 309), (316, 318))
PROTOMER = {'A': '#168A85', 'B': '#4C71A7'}
HEAD = {'A': '#4AC3AB', 'B': '#78ACD5'}
STRAND = {'E': '#964BA1', 'F': '#CA76B5'}
DNA_INK = '#752881'
IPTG = '#E9A027'
IPTG_INK = '#925311'
GAP = '#9D3566'
OMIT = {'selector': {}, 'omit': True}


#============================================
def is_ca(atom: landmarks.Atom) -> bool:
	"""Select the C-alpha sites in the two corresponding protein chains."""
	return atom.polymer and atom.chain in PROTOMER and atom.name == 'CA'


#============================================
def matches_span(atom: landmarks.Atom, spans: tuple[tuple[int, int], ...]) -> bool:
	"""Test a residue number against inclusive author numbering spans."""
	return any(start <= atom.number <= end for start, end in spans)


#============================================
def residue_key(atom: landmarks.Atom) -> tuple[str, int, str, str]:
	"""Pair the same residue chemistry and author identity across poses."""
	return atom.residue


#============================================
def selected(source: landmarks.Atoms, operator: bool) -> landmarks.Atoms:
	"""Keep a dimer plus the complete modeled operator or two IPTGs."""
	protein = source.select(is_ca)
	start = 1 if operator else 62
	expected_sites = {(chain, number) for chain in PROTOMER for number in range(start, 358)}
	if {(a.chain, a.number) for a in protein.atoms} != expected_sites:
		raise ValueError(f'LacI C-alpha coverage changed in {source.source.name}')
	if any(atom.insert or atom.alt for atom in protein.atoms):
		raise ValueError(f'Review LacI C-alpha identities in {source.source.name}')
	if operator:
		bound = source.select(lambda atom: atom.polymer and atom.chain in STRAND)
		for chain in STRAND:
			positions = {atom.position for atom in bound.atoms if atom.chain == chain}
			if positions != set(range(1, 22)):
				raise ValueError(f'Expected a complete 21-base operator strand in chain {chain}')
	else:
		bound = source.select(lambda atom: not atom.polymer and atom.component == 'IPT'
			and atom.chain in PROTOMER)
		for chain in PROTOMER:
			sites = [atom for atom in bound.atoms if atom.chain == chain]
			if len(sites) != 15 or len({atom.residue for atom in sites}) != 1:
				raise ValueError(f'Expected one complete 15-heavy-atom IPTG in chain {chain}')
	rows = {atom.row for atom in (*protein.atoms, *bound.atoms)}
	result = source.select(lambda atom: atom.row in rows)
	return result


#============================================
def gap_points(atoms: landmarks.Atoms) -> tuple[numpy.ndarray, numpy.ndarray]:
	"""Return the measured alpha carbons on opposite sides of the dimer interface."""
	first = atoms.point(lambda a: a.chain == 'A' and a.number == 117
		and a.component == 'GLN' and a.name == 'CA')
	second = atoms.point(lambda a: a.chain == 'B' and a.number == 118
		and a.component == 'ARG' and a.name == 'CA')
	return first, second


#============================================
def whole_panel(atoms: landmarks.Atoms, operator: bool) -> study.Panel:
	"""Reveal the bound molecule and preserve the context of the matched dimer."""
	chains = [study.paint(color, 2.55, chain=chain, kind='polymer', atom_name='CA')
		for chain, color in PROTOMER.items()]
	if operator:
		dna = [study.paint(color, 1.24, chain=chain, kind='polymer')
			for chain, color in STRAND.items()]
		heads = [study.paint(color, 2.48, chain=chain, kind='polymer', start=1, end=45)
			for chain, color in HEAD.items()]
		hinges = [study.paint(color, 2.04, chain=chain, kind='polymer', start=50, end=58)
			for chain, color in HEAD.items()]
		focus = [*dna, *heads, *hinges]
		# These sites face the viewer at the exposed ends of the respective features.
		dna_tip = atoms.point(lambda a: a.chain == 'E' and a.position == 1 and a.name == "O5'")
		head_tip = atoms.point(lambda a: a.chain == 'B' and a.number == 33 and a.name == 'CA')
		pins = (study.Pin('Operator DNA', dna_tip, (.19, .10), DNA_INK),
			study.Pin('Headpieces', head_tip, (.82, .30), '#266373'))
	else:
		focus = [study.paint('#FFCF70', 1.18, residue_name='IPT', element='O'),
			study.paint(IPTG, 1.23, residue_name='IPT')]
		# Anchor the two leaders to outward-facing atoms of the two measured ligands.
		right = atoms.point(lambda a: a.chain == 'A' and a.component == 'IPT' and a.name == 'O4')
		left = atoms.point(lambda a: a.chain == 'B' and a.component == 'IPT' and a.name == "C2'")
		pins = (study.Pin('IPTG', left, (.21, .61), IPTG_INK),
			study.Pin('IPTG', right, (.79, .53), IPTG_INK))
	panel = study.Panel(atoms, [*focus, *chains, OMIT], pins=pins, focus=focus, wash=.50)
	return panel


#============================================
def interface_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Magnify the same interchain C-alpha gap in both poses."""
	region = atoms.select(lambda a: is_ca(a) and 104 <= a.number <= 129)
	first, second = gap_points(region)
	markers = [study.paint(GAP, 1.64, chain=chain, start=number, end=number)
		for chain, number in (('A', 117), ('B', 118))]
	context = [study.paint(color, 2.23, chain=chain) for chain, color in PROTOMER.items()]
	pins = (study.Pin('Gln117', first, (.17, .15), GAP),
		study.Pin('Arg118', second, (.8, .15), GAP))
	panel = study.Panel(region, [*markers, *context, OMIT], pins=pins,
		spans=(study.Span(first, second, GAP),), focus=[*markers], wash=.24)
	return panel


#============================================
def camera_axes(operator: landmarks.Atoms, fixed: landmarks.Atoms,
	first_gap: tuple[numpy.ndarray, numpy.ndarray],
	second_gap: tuple[numpy.ndarray, numpy.ndarray],
) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
	"""Separate the whole dimer and face the core gap broadside in the inset."""
	dna = operator.select(lambda a: a.chain in STRAND)
	ends = [dna.point(lambda a: a.chain == chain and a.position == position and a.name == "C1'")
		for chain, position in (('E', 21), ('F', 2), ('E', 2), ('F', 21))]
	axis = ends[0] + ends[1] - ends[2] - ends[3]
	up = dna.xyz.mean(axis=0) - fixed.xyz.mean(axis=0)
	up = up / numpy.linalg.norm(up)
	front = numpy.cross(axis, up)
	front = front / numpy.linalg.norm(front)
	right = numpy.cross(up, front)
	# Turn the operator view until both IPTGs separate beneath the DNA cap.
	yaw, pitch = numpy.radians((-42, -16))
	horizontal = front * numpy.cos(yaw) + right * numpy.sin(yaw)
	toward = horizontal * numpy.cos(pitch) + up * numpy.sin(pitch)
	gap_axis = (first_gap[1] - first_gap[0]) + (second_gap[1] - second_gap[0])
	# Choose the side with the first residue on the left.
	inset_toward = numpy.cross(gap_axis, up)
	result = toward, up, inset_toward
	return result


#============================================
def lesson() -> study.Study:
	"""Prepare the two independent, experimentally measured LacI poses."""
	operator = selected(landmarks.read('1LBG'), operator=True)
	iptg = selected(landmarks.read('1LBH'), operator=False)
	fixed_ca, moving_ca = operator.select(is_ca).match(iptg.select(is_ca), residue_key)
	if len(fixed_ca.atoms) != 592:
		raise ValueError('Expected identical C-alpha residue identities across LacI residues 62-357')
	fixed, moving = (atoms.select(lambda a: matches_span(a, C_CORE))
		for atoms in (fixed_ca, moving_ca))
	fit = landmarks.fit(iptg, moving_anchors=moving, fixed_anchors=fixed)
	aligned = fit.atoms
	fixed_ca, aligned_ca = fixed_ca.match(aligned.select(is_ca), residue_key)
	first_gap, second_gap = gap_points(operator), gap_points(aligned)
	gaps = [float(numpy.linalg.norm(a - b)) for a, b in (first_gap, second_gap)]
	centroid_shifts = {}
	for chain in PROTOMER:
		first, second = (atoms.select(lambda a: a.chain == chain and matches_span(a, N_CORE))
			for atoms in (fixed_ca, aligned_ca))
		delta = second.xyz.mean(axis=0) - first.xyz.mean(axis=0)
		centroid_shifts[chain] = float(numpy.linalg.norm(delta))
	toward, up, inset_toward = camera_axes(operator, fixed, first_gap, second_gap)
	main_angles = study.angles(tuple(toward), tuple(up))
	inset_angles = study.angles(tuple(inset_toward), tuple(up))
	states = (
		study.State('Operator-bound LacI', '1LBG', 'The LacI headpieces bind operator DNA.',
			f'C\u03b1 gap across the dimer: {gaps[0]:.1f} \u00c5',
			whole_panel(operator, True), interface_panel(operator)),
		study.State('IPTG-bound LacI', '1LBH',
			'IPTG binds in the core and lowers operator affinity. The headpieces are unresolved here.',
			f'C\u03b1 gap across the dimer: {gaps[1]:.1f} \u00c5',
			whole_panel(aligned, False), interface_panel(aligned)),
	)
	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest,
			'deposit': f'https://www.rcsb.org/structure/{atoms.source.stem}'}
			for atoms in (operator, iptg)],
		'primary_reference': 'https://doi.org/10.1126/science.271.5253.1247',
		'registration': {
			'fixed': '1LBG selected operator complex', 'moving': '1LBH selected IPTG complex',
			'fit': 'Proper least-squares fit on C-terminal core C-alpha sites, author A/B to A/B',
			'anchor_spans': C_CORE, 'paired_sites': len(fixed.atoms),
			'rotation_row_vector': fit.rotation.tolist(), 'translation_angstrom': fit.translation.tolist(),
			'anchor_rmsd_angstrom': fit.rmsd,
		},
		'selection': {
			'1LBG': 'LacI author A/B (label E/F) and operator DNA author E/F (label A/B)',
			'1LBH': 'LacI author A/B (label A/B) and both IPTG molecules (label E/F)',
			'main_atoms': [len(operator.atoms), len(iptg.atoms)],
			'inset': 'Author A/B residues 104-129, with guides between A:Gln117 and B:Arg118 C-alpha',
		},
		'measurements': {
			'gap_angstrom_in_1lbg_and_1lbh': gaps, 'n_terminal_core_spans': N_CORE,
			'n_terminal_core_centroid_shift_angstrom_by_chain': centroid_shifts,
		},
		'omissions': 'Second LacI dimer and its bound molecules in each deposit; non-C-alpha protein '
			'heavy atoms in 1LBH. The 1LBG protein model contains only C-alpha sites. Both models '
			'lack 358-360 and 1LBH also lacks resolved residues 1-61. No symmetry expansion.',
		'interpretation': 'The registered models place the operator by the DNA-binding headpieces '
			'and IPTG in the core. The inset measures a change in core geometry. Reduced operator '
			'affinity is a biochemical effect of the synthetic inducer IPTG. Allolactose is the '
			'natural inducer. Cuts compare deposits without inferring a binding pathway or timing.',
	}
	result = study.Study('laci', 'LacI senses an inducer',
		'Does IPTG bind where operator DNA binds, or does it bind elsewhere?',
		'Between the LacI chains', main_angles, states, evidence, inset_angles=inset_angles)
	return result


#============================================
def main() -> None:
	"""Build the LacI lesson with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
