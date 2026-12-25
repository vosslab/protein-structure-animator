#!/usr/bin/env python3
"""Compare P/P and P/E tRNA in the 4V9D ribosome with a fixed 30S view."""

# PIP3 modules
import Bio.PDB.MMCIF2Dict
import numpy

# Local modules
import protein_animator.cli
import protein_animator.landmarks as landmarks
import protein_animator.study as study
import protein_animator.study_delivery as study_delivery


ASSEMBLIES = ('2', '1')
KEY_CHAINS = {
	'2': {'16S rRNA': ('Y', 'BA'), '23S rRNA': ('AC', 'DA'),
		'50S ribosomal protein L5': ('FC', 'DF'),
		'phenylalanine specific transfer RNA': ('TA', 'BV'), 'messenger RNA': ('UA', 'BX')},
	'1': {'16S rRNA': ('A', 'AA'), '23S rRNA': ('VA', 'CA'),
		'50S ribosomal protein L5': ('AB', 'CF'),
		'phenylalanine specific transfer RNA': ('V', 'AV'), 'messenger RNA': ('W', 'AX'),
		'ribosome recycling factor': ('X', 'AY')},
}
SMALL_CORE = ((20, 550), (570, 885), (1402, 1498))
LARGE_CORE = ((1, 1029), (1125, 2100), (2197, 2903))
EYE = (-.840757, -.443837, .310058)
UP = (-.065803, -.484669, -.872219)
SMALL = '#508CB4'
LARGE = '#CF987F'
L5 = '#A0422B'
TRNA = '#298B76'
ANTICODON = '#2F59AA'
CCA = '#A93068'
CODON = '#BC791B'
RRF = '#7554A5'
OMIT = {'selector': {}, 'omit': True}


#============================================
def assembly_labels(data: dict, assembly: str) -> set[str]:
	"""Select one author assembly by label asym IDs, verifying its identity operation."""
	generation = 'pdbx_struct_assembly_gen'
	row, = [(operation, labels) for identifier, operation, labels in zip(
		data[f'_{generation}.assembly_id'], data[f'_{generation}.oper_expression'],
		data[f'_{generation}.asym_id_list'], strict=True) if identifier == assembly]
	operation, labels = row
	if operation != '1' or data['_pdbx_struct_oper_list.type'] != ['identity operation']:
		raise ValueError(f'Expected identity-only coordinates for 4V9D assembly {assembly}')
	return set(labels.split(','))


#============================================
def polymer_names(data: dict) -> dict[str, str]:
	"""Use the depositor's entity descriptions to identify the role of each label chain."""
	descriptions = dict(zip(data['_entity.id'], data['_entity.pdbx_description'], strict=True))
	entities = set(data['_entity_poly.entity_id'])
	names = {label: descriptions[entity] for label, entity in zip(
		data['_struct_asym.id'], data['_struct_asym.entity_id'], strict=True) if entity in entities}
	return names


#============================================
def assembly_atoms(atoms: landmarks.Atoms, assembly: str, labels: set[str],
	names: dict[str, str]) -> landmarks.Atoms:
	"""Keep the complete measured polymers from the requested particle."""
	result = atoms.select(lambda atom: atom.polymer and atom.label in labels)
	observed = {atom.label: atom.chain for atom in result.atoms}
	expected = KEY_CHAINS[assembly]
	if set(observed) != names.keys() & labels or len(set(observed.values())) != len(observed):
		raise ValueError(f'Unexpected polymer chains in 4V9D assembly {assembly}')
	for role, (label, author) in expected.items():
		if observed[label] != author or names[label] != role:
			raise ValueError(f'Expected {role} as {label} [{author}] in assembly {assembly}')
	factors = [label for label in observed if names[label] == 'ribosome recycling factor']
	if bool(factors) != (assembly == '1'):
		raise ValueError(f'Unexpected recycling factor inventory in assembly {assembly}')
	return result


#============================================
def phosphorus(atoms: landmarks.Atoms, label: str,
	ranges: tuple[tuple[int, int], ...]) -> landmarks.Atoms:
	"""Measure an rRNA core using phosphorus at the supplied author residue ranges."""
	result = atoms.select(lambda atom: atom.label == label and atom.name == 'P'
		and any(first <= atom.number <= last for first, last in ranges))
	return result


#============================================
def paired_phosphorus(reference: landmarks.Atoms, rotated: landmarks.Atoms,
	role: str, ranges: tuple[tuple[int, int], ...]) -> tuple[landmarks.Atoms, landmarks.Atoms]:
	"""Match same-component rRNA sites on author residue number and insertion code."""
	fixed = phosphorus(reference, KEY_CHAINS['2'][role][0], ranges)
	moving = phosphorus(rotated, KEY_CHAINS['1'][role][0], ranges)
	result = fixed.match(moving, lambda atom: (atom.number, atom.insert, atom.component))
	return result


#============================================
def registration(reference: landmarks.Atoms, moving: landmarks.Atoms,
) -> tuple[landmarks.Atoms, dict]:
	"""Align the whole rotated particle to the P/P 30S core and measure the relative 50S turn."""
	fixed_30s, moving_30s = paired_phosphorus(reference, moving, '16S rRNA', SMALL_CORE)
	fit_30s = landmarks.fit(moving, moving_anchors=moving_30s, fixed_anchors=fixed_30s)
	fixed_50s, aligned_50s = paired_phosphorus(reference, fit_30s.atoms, '23S rRNA', LARGE_CORE)
	fit_50s = landmarks.fit(fixed_50s, moving_anchors=fixed_50s, fixed_anchors=aligned_50s)
	cosine = numpy.clip((numpy.trace(fit_50s.rotation) - 1) / 2, -1, 1)
	record = {
		'fit': 'Proper rigid fit of assembly 1 onto assembly 2 on paired 16S P atoms',
		'16s_author_ranges': SMALL_CORE, '16s_sites': len(fixed_30s.atoms),
		'16s_rmsd_angstrom': fit_30s.rmsd,
		'rotation_row_vector': fit_30s.rotation.tolist(), 'translation_angstrom': fit_30s.translation.tolist(),
		'rotation_determinant': float(numpy.linalg.det(fit_30s.rotation)),
		'23s_author_ranges': LARGE_CORE, '23s_sites': len(fixed_50s.atoms),
		'23s_core_relative_turn_degrees': float(numpy.degrees(numpy.arccos(cosine))),
		'23s_post_fit_rmsd_angstrom': fit_50s.rmsd,
	}
	return fit_30s.atoms, record


#============================================
def point(atoms: landmarks.Atoms, chain: str, number: int, component: str,
	name: str) -> numpy.ndarray:
	"""Get one exact author-numbered site on the specified label chain."""
	result = atoms.point(lambda atom: atom.label == chain and atom.number == number
		and atom.insert == '' and atom.component == component and atom.name == name)
	return result


#============================================
def distance(first: numpy.ndarray, second: numpy.ndarray) -> float:
	"""Return the separation of two measured sites in Angstroms."""
	result = float(numpy.linalg.norm(first - second))
	return result


#============================================
def measurements(endpoints: tuple[landmarks.Atoms, landmarks.Atoms]) -> dict:
	"""Measure the two ends of the tRNA and the contacts that identify both P and E sites."""
	reference, rotated = endpoints
	trna = (KEY_CHAINS['2']['phenylalanine specific transfer RNA'][0],
		KEY_CHAINS['1']['phenylalanine specific transfer RNA'][0])
	displacements = {f'{base}{number}': distance(point(reference, trna[0], number, base, "C1'"),
		point(rotated, trna[1], number, base, "C1'")) for number, base in (
		(34, 'G'), (35, 'A'), (36, 'A'), (74, 'C'), (75, 'C'), (76, 'A'))}
	codon = tuple(KEY_CHAINS[assembly]['messenger RNA'][0] for assembly in ASSEMBLIES)
	p_codon = distance(point(reference, codon[0], 17, 'U', "C1'"),
		point(rotated, codon[1], 17, 'U', "C1'"))
	contacts = {}
	l5_sites = []
	for index, (assembly, atoms) in enumerate(zip(ASSEMBLIES, endpoints, strict=True)):
		large = KEY_CHAINS[assembly]['23S rRNA'][0]
		trna_chain = trna[index]
		contacts[assembly] = {
			'tRNA A35 N1 to mRNA U17 N3': distance(point(atoms, trna_chain, 35, 'A', 'N1'),
				point(atoms, codon[index], 17, 'U', 'N3')),
			'tRNA A36 N6 to mRNA U16 O4': distance(point(atoms, trna_chain, 36, 'A', 'N6'),
				point(atoms, codon[index], 16, 'U', 'O4')),
			'tRNA C74 N3 to 23S G2252 N1 (P loop)': distance(
				point(atoms, trna_chain, 74, 'C', 'N3'), point(atoms, large, 2252, 'G', 'N1')),
			'tRNA A76 O3\' to 23S C2394 N3 (E site)': distance(
				point(atoms, trna_chain, 76, 'A', "O3'"), point(atoms, large, 2394, 'C', 'N3')),
		}
		marker = KEY_CHAINS[assembly]['50S ribosomal protein L5'][0]
		l5_sites.append(point(atoms, marker, 92, 'GLY', 'CA'))
	result = {
		'trna_c1_prime_shift_angstrom': displacements,
		'mrna_u17_c1_prime_shift_angstrom': p_codon,
		'l5_gly92_ca_shift_angstrom': distance(*l5_sites),
		'contact_distances_angstrom_by_assembly': contacts,
	}
	return result


#============================================
def rna_rules(trna: str, mrna: str, radius: float) -> list[dict]:
	"""Paint the P-codon, anticodon, CCA tip and their connected RNA chains."""
	result = [
		study.paint(ANTICODON, radius, chain=trna, start=34, end=36),
		study.paint(CCA, radius, chain=trna, start=74, end=76),
		study.paint(TRNA, radius, chain=trna),
		study.paint(CODON, radius, chain=mrna, start=16, end=18),
		study.paint('#DEB979', radius, chain=mrna),
	]
	return result


#============================================
def main_panel(atoms: landmarks.Atoms, assembly: str, names: dict[str, str]) -> study.Panel:
	"""Keep each subunit in view and expose the tRNA and its ligands between them."""
	chains = KEY_CHAINS[assembly]
	marker_label, marker = chains['50S ribosomal protein L5']
	_, trna = chains['phenylalanine specific transfer RNA']
	_, mrna = chains['messenger RNA']
	selected = atoms.select(lambda atom: atom.name in ('CA', 'P', "C1'"))
	author = {atom.label: atom.chain for atom in selected.atoms}
	if set(author) != {atom.label for atom in atoms.atoms}:
		raise ValueError('Every polymer chain needs at least one backbone marker')
	marker_point = point(selected, marker_label, 92, 'GLY', 'CA')
	small = point(selected, chains['16S rRNA'][0], 459, 'A', 'P')
	pins = (
		study.Pin('30S', small, (.14, .22), '#376F98'),
		study.Pin('L5 on 50S', marker_point, (.89, .48), L5),
	)
	emphasis = [*rna_rules(trna, mrna, 2.6), study.paint(L5, 2.65, chain=marker)]
	if assembly == '1':
		factor_label, factor = chains['ribosome recycling factor']
		emphasis.append(study.paint(RRF, 2.5, chain=factor))
		factor_point = point(selected, factor_label, 106, 'LEU', 'CA')
		pins += (study.Pin('RRF', factor_point, (.15, .39), RRF),)
	context = []
	for label, chain in author.items():
		name = names[label]
		if name in ('16S rRNA', '23S rRNA', '5S rRNA'):
			color = SMALL if name == '16S rRNA' else LARGE
			context.append(study.paint(color, 2.65, chain=chain))
		elif name.startswith(('30S ribosomal protein ', '50S ribosomal protein ')):
			color = '#86B0C8' if name.startswith('30S') else '#ECC2AA'
			context.append(study.paint(color, 2.8, chain=chain))
	result = study.Panel(selected, [*emphasis, *context, OMIT], pins=pins,
		focus=[*emphasis, OMIT], wash=.48)
	return result


#============================================
def inset_panel(atoms: landmarks.Atoms, assembly: str) -> study.Panel:
	"""Isolate the two measured RNA chains so both ends of the tRNA remain visible."""
	chains = KEY_CHAINS[assembly]
	trna, trna_author = chains['phenylalanine specific transfer RNA']
	mrna, mrna_author = chains['messenger RNA']
	selected = atoms.select(lambda atom: atom.label in (trna, mrna))
	rules = [*rna_rules(trna_author, mrna_author, 1.32), OMIT]
	acceptor = 'CCA at P' if assembly == '2' else 'CCA at E'
	acceptor_at = (.12, .94) if assembly == '2' else (.31, .90)
	pins = (
		study.Pin(acceptor, point(selected, trna, 76, 'A', 'N1'), acceptor_at, CCA),
		study.Pin('Anticodon', point(selected, trna, 35, 'A', "C1'"), (.64, .14), ANTICODON),
		study.Pin('P codon', point(selected, mrna, 17, 'U', "C1'"), (.15, .29), CODON),
	)
	result = study.Panel(selected, rules, pins=pins)
	return result


#============================================
def lesson() -> study.Study:
	"""Prepare the two deposited recycling-related poses with their evidence."""
	deposit = landmarks.read('4V9D')
	data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(deposit.source))
	names = polymer_names(data)
	labels = tuple(assembly_labels(data, assembly) for assembly in ASSEMBLIES)
	reference, moving = tuple(assembly_atoms(deposit, assembly, members, names)
		for assembly, members in zip(ASSEMBLIES, labels, strict=True))
	aligned, fit = registration(reference, moving)
	measure = measurements((reference, aligned))
	shift = measure['trna_c1_prime_shift_angstrom']['A76']
	turn = fit['23s_core_relative_turn_degrees']
	first = study.State('Classical P/P', '4V9D \u00b7 assembly 2',
		'Both ends of the tRNA occupy P sites, one on each subunit.',
		'GAA pairs with the UUC codon at the 30S P site.',
		main_panel(reference, '2', names), inset_panel(reference, '2'))
	second = study.State('RRF-stabilized P/E', '4V9D \u00b7 assembly 1',
		f'The 50S turns about {turn:.0f}\u00b0 and the CCA tip reaches its E site.',
		f'A76 shifts {shift:.1f} \u00c5. The anticodon stays paired.',
		main_panel(aligned, '1', names), inset_panel(aligned, '1'))
	evidence = {
		'input': {'source': deposit.source.name, 'sha256': deposit.digest,
			'entry': 'https://www.rcsb.org/structure/4V9D',
			'paper': 'https://doi.org/10.1126/science.1202692'},
		'assembly_order': list(ASSEMBLIES),
		'key_chains_label_then_author': KEY_CHAINS,
		'registration': fit, 'measurements': measure,
		'interpretation': '4V9D captures one deacylated tRNA-Phe per particle. P/P and P/E specify '
			'its anticodon site on the 30S, then its acceptor site on the 50S. The RRF-stabilized '
			'P/E pose represents an early recycling intermediate. Deposited endpoint holds and '
			'illustrative timing establish neither an intermediate path nor kinetic rates.',
		'selections': {
			'main': 'Every deposited polymer chain represented by C-alpha, P and C1\' atoms.',
			'focus': 'A second native exposure reveals tRNA, mRNA, L5 and rotated-state RRF.',
			'inset': 'All measured heavy atoms of tRNA and synthetic mRNA. '
				'Highlight G34-A35-A36, C74-C75-A76 and U16-U17-C18 by author numbering.',
			'polymer_atom_counts': [len(reference.atoms), len(moving.atoms)],
			'main_atom_counts': [len(state.main.atoms.atoms) for state in (first, second)],
			'inset_atom_counts': [len(state.inset.atoms.atoms) for state in (first, second)],
		},
		'omissions': {
			'nonpolymer_atom_counts': [sum(not atom.polymer and atom.label in members
				for atom in deposit.atoms) for members in labels],
			'nonpolymers': 'Ions and water. Main context simplifies to backbone atom sites. '
				'The inset removes ribosomal subunits and RRF.',
			'model_limits': 'Both copies lack S14 auth 37-40 and 23S 886-891. '
				'Assembly 2 also lacks 23S A1847. Its 5S and L27 start at auth 2 and 7. '
				'Assembly 1 lacks 16S U1540 and mRNA A4. L27 has side-chain gaps. '
				'There is no L1 protein in this deposit. No missing atoms are rebuilt.',
		},
	}
	result = study.Study('ribosome', 'A ribosome ratchets with tRNA',
		'When the large subunit turns, which end of the tRNA changes sites?',
		'tRNA and its codon', study.angles(EYE, UP), (first, second), evidence)
	return result


#============================================
def main() -> None:
	"""Render the fixed-camera poses and teaching holds."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
