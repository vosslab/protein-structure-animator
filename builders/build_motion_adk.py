#!/usr/bin/env python3
"""Compare open and Ap5A-bound adenylate kinase in one fixed view."""

# PIP3 modules
import numpy

# Local modules
import protein_animator.cli
import protein_animator.morph as morph
import protein_animator.study as study
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


DOMAINS = {
	'CORE': ((1, 29), (68, 117), (161, 214)),
	'NMP': ((30, 67),),
	'LID': ((118, 160),),
}
COLORS = {'CORE': '#677C98', 'NMP': '#08A897', 'LID': '#FAAC35'}
INK = {'CORE': '#364968', 'NMP': '#056558', 'LID': '#8B4A08'}
CLEFT = ((9, 18), (51, 60), (84, 90), (118, 124), (130, 138), (161, 165), (198, 205))
GUIDES = {'NMP': (54, 163), 'LID': (131, 18)}
EYE = (.69252945, .25238327, -.67580000)
UP = (.12993859, -.96512213, -.22727786)
INSET_ROLL = 15
LIGAND_INK = '#8F2161'
LIGAND_RULES = [
	study.paint('#EC8BCD', 1.11, residue_name='AP5', element='P'),
	study.paint('#D13A8A', 1.04, residue_name='AP5'),
]
OMIT = {'selector': {}, 'omit': True}


#============================================
def is_ca(atom: landmarks.Atom) -> bool:
	"""Select the chain A C-alpha trace in model 1."""
	return atom.polymer and atom.chain == 'A' and atom.name == 'CA'


#============================================
def is_ligand(atom: landmarks.Atom) -> bool:
	"""Select the shared and alternate B positions of the chain A inhibitor."""
	return (not atom.polymer and atom.chain == 'A' and atom.label == 'C'
		and atom.number == 215 and atom.component == 'AP5' and atom.alt in ('', 'B'))


#============================================
def in_ranges(number: int, ranges: tuple[tuple[int, int], ...]) -> bool:
	"""Check a residue number against inclusive author sequence intervals."""
	return any(start <= number <= end for start, end in ranges)


#============================================
def ca_point(atoms: landmarks.Atoms, number: int) -> numpy.ndarray:
	"""Return one chain A C-alpha landmark."""
	return atoms.point(lambda atom: is_ca(atom) and atom.number == number)


#============================================
def validate_trace(atoms: landmarks.Atoms) -> None:
	"""Require a complete and unambiguous ordered C-alpha trace."""
	if tuple(atom.number for atom in atoms.atoms) != tuple(range(1, 215)) or any(
		atom.insert or atom.alt or atom.position != atom.number or atom.occupancy != 1
		for atom in atoms.atoms
	):
		raise ValueError(f'Expected 214 unique, fully occupied C-alpha sites in {atoms.source.name}')


#============================================
def protein_rules(radius: float) -> list[dict]:
	"""Paint the same experimental domains in both views."""
	return [study.paint(COLORS[domain], radius, chain='A', start=start, end=end,
		kind='polymer', atom_name='CA')
		for domain, ranges in DOMAINS.items() for start, end in ranges]


#============================================
def cleft_guides(atoms: landmarks.Atoms) -> tuple[study.Span, ...]:
	"""Use two C-alpha pairs to mark how the gaps toward the CORE narrow."""
	return tuple(study.Span(ca_point(atoms, pair[0]), ca_point(atoms, pair[1]), INK[domain])
		for domain, pair in GUIDES.items())


#============================================
def panels(atoms: landmarks.Atoms, *, bound: bool = False) -> tuple[study.Panel, study.Panel]:
	"""Show the whole chain and isolate the cleft between its binding domains."""
	ligand_rules = LIGAND_RULES if bound else []
	main_pins = (
		study.Pin('ATP-binding LID', ca_point(atoms, 150), (.16, .88), INK['LID']),
		study.Pin('AMP-binding NMP', ca_point(atoms, 60), (.80, .14), INK['NMP']),
		study.Pin('CORE', ca_point(atoms, 75), (.87, .88), INK['CORE']),
	)
	main = study.Panel(atoms, [*ligand_rules, *protein_rules(2.55), OMIT], pins=main_pins)
	cleft = atoms.select(lambda atom: is_ligand(atom) or (is_ca(atom) and in_ranges(atom.number, CLEFT)))
	cleft_rules = [*ligand_rules, *protein_rules(1.66), OMIT]
	if bound:
		phosphate = cleft.point(lambda atom: is_ligand(atom) and atom.name == 'PD')
		pin = study.Pin('Ap5A inhibitor', phosphate, (.50, .14), LIGAND_INK)
		inset = study.Panel(cleft, cleft_rules, pins=(pin,), focus=LIGAND_RULES, wash=.67)
	else:
		inset = study.Panel(cleft, cleft_rules, spans=cleft_guides(cleft))
	return main, inset


#============================================
def distance(a: numpy.ndarray, b: numpy.ndarray) -> float:
	"""Return the Cartesian distance in Angstroms."""
	return float(numpy.linalg.norm(a - b))


#============================================
def endpoint_metrics(start: landmarks.Atoms, end: landmarks.Atoms) -> dict:
	"""Report distinct centroid, domain RMS and illustrative C-alpha gap measurements."""
	core_centers = [atoms.select(lambda atom: in_ranges(atom.number, DOMAINS['CORE']))
		.xyz.mean(axis=0) for atoms in (start, end)]
	metrics = {}
	for domain, ranges in DOMAINS.items():
		opening, closing = (atoms.select(lambda atom: in_ranges(atom.number, ranges)).xyz
			for atoms in (start, end))
		centers = (opening.mean(axis=0), closing.mean(axis=0))
		metrics[domain] = {'ca_count': len(opening),
			'centroid_to_core_angstrom': [distance(center, core) for center, core in zip(
				centers, core_centers, strict=True)],
			'centroid_shift_angstrom': distance(*centers),
			'ca_rms_displacement_angstrom': landmarks.rmsd(opening, closing),
		}
		if domain in GUIDES:
			first, second = GUIDES[domain]
			metrics[domain]['guide_author_ca_sites'] = (first, second)
			metrics[domain]['guide_gap_angstrom'] = [distance(ca_point(atoms, first), ca_point(atoms, second))
				for atoms in (start, end)]
	return metrics


#============================================
def lesson() -> study.Study:
	"""Build experimental chain A holds and an illustrative domain-closure interval."""
	open_source = landmarks.read('4AKE')
	closed_source = landmarks.read('1AKE')
	open_ca, closed_ca = (atoms.select(is_ca) for atoms in (open_source, closed_source))
	for atoms in (open_ca, closed_ca):
		validate_trace(atoms)
	keys = tuple(atom.residue for atom in open_ca.atoms)
	if keys != tuple(atom.residue for atom in closed_ca.atoms):
		raise ValueError('4AKE and 1AKE chain A C-alpha residue identities differ')
	open_core, closed_core = (atoms.select(lambda atom: in_ranges(atom.number, DOMAINS['CORE']))
		for atoms in (open_ca, closed_ca))
	fit = landmarks.fit(open_ca, moving_anchors=open_core, fixed_anchors=closed_core)
	start = fit.atoms
	closed = closed_source.select(lambda atom: is_ca(atom) or is_ligand(atom))
	ap5 = closed.select(is_ligand)
	if len({atom.name for atom in ap5.atoms}) != 57 or len(ap5.atoms) != 57 or sum(
		atom.alt == 'B' for atom in ap5.atoms
	) != 7:
		raise ValueError('Expected 50 shared and seven alternate B Ap5A heavy-atom sites')
	splits = tuple(('A', number) for number in (30, 68, 118, 161))
	path = morph.Path(start.xyz, closed_ca.xyz, keys, splits)
	states = (
		study.State('Open enzyme', '4AKE A',
			'The LID and NMP stand away from the CORE, leaving the cleft open.',
			'Guides connect each binding domain to the CORE.', *panels(start)),
		study.State('Closed with Ap5A', '1AKE A',
			'Both domains close toward the CORE around the Ap5A inhibitor.',
			'Ap5A spans the ATP and AMP sites.', *panels(closed, bound=True)),
	)

	def interpolate(progress: float) -> study.State:
		"""Track both domains during the interpolated comparison."""
		if progress == 0:
			return states[0]
		if progress == 1:
			return states[1]
		atoms = start.moved(path.coordinates(progress))
		return study.State('Illustrated domain closure', 'Endpoint interpolation',
			'Follow the gold LID and teal NMP as they approach the CORE.',
			'The guides follow the same C-alpha sites.', *panels(atoms))

	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest,
			'deposit': f'https://www.rcsb.org/structure/{atoms.source.stem}'}
			for atoms in (open_source, closed_source)],
		'selection': 'One wild-type E. coli adenylate kinase polypeptide (author chain A) per deposit',
		'endpoint_order': ['4AKE open apo', '1AKE closed with Ap5A'],
		'domain_ranges': DOMAINS,
		'domain_source': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC2561047/',
		'fit': {'fixed': '1AKE A', 'moving': '4AKE A', 'method': 'Proper Kabsch fit on CORE C-alpha',
			'anchors': len(open_core.atoms), 'anchor_rmsd_angstrom': fit.rmsd,
			'rotation_determinant': float(numpy.linalg.det(fit.rotation)),
			'rotation_row_vector': fit.rotation.tolist(), 'translation_angstrom': fit.translation.tolist()},
		'domains': endpoint_metrics(start, closed_ca),
		'ligand': {'component': 'AP5', 'name': "Bis(adenosine)-5'-pentaphosphate",
			'site': '1AKE auth A:215, label asym C', 'heavy_atoms': len(ap5.atoms),
			'alternate': '50 shared atoms and seven alternate B atoms',
			'pd_o3d_angstrom': distance(*(ap5.point(lambda atom: atom.name == name)
				for name in ('PD', 'O3D'))),
			'interpretation': 'Bisubstrate inhibitor spans ATP and AMP sites in the bound pose',
			'site_source': 'https://doi.org/10.1016/0022-2836(92)90582-5'},
		'camera': 'Fixed eye and up in deposited 1AKE coordinates, chosen to preserve in-plane '
			'domain displacement and separation. The inset rolls 15 degrees about the same sightline.',
		'omissions': {'protein': 'Chain B and chain A atoms other than C-alpha, including Arg167 '
			'side-chain conformers', 'solvent': 'All waters (72 and 241 in chain A)',
			'ligand': 'Chain B Ap5A and chain A Ap5A alternate A', 'inset_ca_ranges': CLEFT},
		'authorship': {'holds': 'Measured endpoints after one rigid fit of open onto closed',
			'interlude': 'Relaxed C-alpha interpolation with group boundaries at A:30, 68, 118, and 161. '
				'Only the closed hold carries deposited Ap5A coordinates.',
			'guides': 'Projected C-alpha gaps illustrate closure. The pairs are geometric landmarks.',
			'exposure': 'A second native inset exposure reveals bound Ap5A while fading protein context.',
			'interpretation': 'The measured endpoints show both binding domains closer to the CORE. '
				'Intermediate poses and timing are illustrative. The comparison does not establish '
				'a kinetic mechanism, a binding order, or an assembly change.'},
	}
	roll = numpy.deg2rad(INSET_ROLL)
	inset_up = numpy.asarray(UP) * numpy.cos(roll) + numpy.cross(UP, EYE) * numpy.sin(roll)
	return study.Study('adk', 'Adenylate kinase',
		'Will one binding domain close toward the CORE, or will both?', 'The nucleotide cleft',
		study.angles(EYE, UP), states, evidence, inset_angles=study.angles(EYE, tuple(inset_up)),
		interpolate=interpolate)


#============================================
def main() -> None:
	"""Build the complete adenylate kinase lesson with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
