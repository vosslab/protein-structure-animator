#!/usr/bin/env python3
"""Compare the deoxy and oxy human hemoglobin tetramers in a fixed view."""

# PIP3 modules
import numpy
import scipy.spatial.transform

# Local modules
import protein_animator.cli
import protein_animator.morph as morph
import protein_animator.study as study
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


CHAINS = {'A': 'A', 'B': 'B', 'C': 'C', 'D': 'D', 'A-2': 'C', 'B-2': 'D'}
PALETTE = {'A': '#1A808A', 'B': '#3B96C4', 'C': '#CE8129', 'D': '#F7A138'}
REFERENCE = '#17596A'
MOBILE = '#925619'
HEME = '#B32966'
AXIAL_VIEW = (157.7431153, 67.2287792, -150.5098266)
INTERFACE_VIEW = (165.5759442, 10.0435408, 174.9928400)
CONTACTS = (
	('Tyr42\u2013Asp99', '#90245C', (('A', 42, 'TYR', 'OH'), ('D', 99, 'ASP', 'OD1'))),
	('Asp94\u2013Asn102', '#3A469B', (('A', 94, 'ASP', 'OD2'), ('D', 102, 'ASN', 'ND2'))),
)
CONTACT_RESIDUES = {site[:3] for _, _, pair in CONTACTS for site in pair}
INSET_SEGMENTS = (('A', 40, 44), ('A', 92, 96), ('D', 97, 104))
OMIT = {'selector': {}, 'omit': True}


#============================================
def ca(atom: landmarks.Atom) -> bool:
	"""Select the measured C-alpha backbone trace."""
	return atom.polymer and atom.name == 'CA'


#============================================
def residue_key(atom: landmarks.Atom) -> tuple[str, int, str, str]:
	"""Map author chains onto the four corresponding globin roles."""
	return CHAINS[atom.chain], atom.number, atom.insert, atom.component


#============================================
def atom_key(atom: landmarks.Atom) -> tuple[str, int, str, str, str]:
	"""Identify the same atom name within a corresponding residue or ligand."""
	return (*residue_key(atom), atom.name)


#============================================
def is_inset(atom: landmarks.Atom) -> bool:
	"""Keep two pairs of side chains and their nearby backbone context."""
	if not atom.polymer:
		return False
	role = CHAINS[atom.chain]
	return (role, atom.number, atom.component) in CONTACT_RESIDUES or (ca(atom) and any(
		role == chain and start <= atom.number <= end for chain, start, end in INSET_SEGMENTS))


#============================================
def contact_points(atoms: landmarks.Atoms, pair: tuple) -> tuple[numpy.ndarray, numpy.ndarray]:
	"""Find the two specific heavy atoms measured for a contact guide."""
	first, second = pair
	a = atoms.point(lambda atom: atom.polymer and atom_key(atom) == (*first[:2], '', *first[2:]))
	b = atoms.point(lambda atom: atom.polymer and atom_key(atom) == (*second[:2], '', *second[2:]))
	return a, b


#============================================
def distance(a: numpy.ndarray, b: numpy.ndarray) -> float:
	"""Measure a three-dimensional separation in Angstroms."""
	return float(numpy.linalg.norm(a - b))


#============================================
def main_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Show four globin chains and a second native exposure of the cofactors."""
	chain_rules = [study.paint(PALETTE[CHAINS[chain]], 3.05, chain=chain,
		kind='polymer', atom_name='CA') for chain in dict.fromkeys(a.chain for a in atoms.atoms)]
	cofactors = [study.paint('#F58CD4', 1.22, residue_name='HEM', element='FE'),
		study.paint(HEME, 1.25, residue_name='HEM'),
		study.paint('#8FCBBC', 1.03, residue_name='OXY')]
	# These corresponding sites stay on the visible surface throughout the motion.
	pins = (
		study.Pin('Reference dimer', atoms.point(lambda atom: ca(atom)
			and (CHAINS[atom.chain], atom.number) == ('A', 82)), (.83, .23), REFERENCE),
		study.Pin('Moving dimer', atoms.point(lambda atom: ca(atom)
			and (CHAINS[atom.chain], atom.number) == ('C', 18)), (.84, .81), MOBILE),
		study.Pin('Heme', atoms.point(lambda atom: atom.chain == 'A'
			and atom.component == 'HEM' and atom.name == 'O2D'), (.75, .11), HEME),
	)
	if any(atom.component == 'OXY' for atom in atoms.atoms):
		bound_oxygen = atoms.point(lambda atom: atom.chain == 'B-2'
			and atom.component == 'OXY' and atom.name == 'O1')
		pins += (study.Pin('Bound oxygen', bound_oxygen, (.16, .28), '#216359'),)
	panel = study.Panel(atoms, [*cofactors, *chain_rules, OMIT], pins=pins,
		focus=[*cofactors, OMIT], wash=.45)
	return panel


#============================================
def inset_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Show both pairs of contacting side chains with explicit distance guides."""
	chain_for = {CHAINS[atom.chain]: atom.chain for atom in atoms.atoms}
	markers = [study.paint(color, .63, chain=chain_for[chain], start=number, end=number,
		residue_name=component, atom_name=name, kind='polymer')
		for _, color, pair in CONTACTS for chain, number, component, name in pair]
	residues = [study.paint(PALETTE[chain], .62, chain=chain_for[chain], start=number,
		end=number, residue_name=component, kind='polymer')
		for chain, number, component in sorted(CONTACT_RESIDUES)]
	context = [study.paint(PALETTE[chain], 1.05, chain=auth, kind='polymer', atom_name='CA')
		for chain, auth in chain_for.items()]
	pins = []
	spans = []
	labels = ((('Tyr42', (.75, .25)), ('Asp99', (.22, .25))),
		(('Asp94', (.76, .65)), ('Asn102', (.23, .79))))
	for (_, color, pair), (first, second) in zip(CONTACTS, labels, strict=True):
		a, b = contact_points(atoms, pair)
		pins.extend((study.Pin(first[0], a, first[1], color), study.Pin(second[0], b, second[1], color)))
		spans.append(study.Span(a, b, color))
	panel = study.Panel(atoms, [*markers, *residues, *context, OMIT], tuple(pins), tuple(spans),
		focus=[*markers, *residues, OMIT], wash=.33)
	return panel


#============================================
def ligand_counts(atoms: landmarks.Atoms, component: str) -> dict[str, int]:
	"""Count the selected ligand atoms by author chain."""
	counts: dict[str, int] = {}
	for atom in atoms.atoms:
		if atom.component == component:
			counts[atom.chain] = counts.get(atom.chain, 0) + 1
	return counts


#============================================
def evidence_for(deoxy: landmarks.Atoms, oxy: landmarks.Atoms, fit: landmarks.Registration,
	anchor_count: int, start: landmarks.Atoms, end: landmarks.Atoms,
	main_endpoints: tuple[landmarks.Atoms, landmarks.Atoms],
	distances: tuple[tuple[float, ...], ...],
) -> dict:
	"""Record endpoint measurements and describe the authored visual comparison."""
	mobile_start = start.select(lambda atom: atom.chain in ('C', 'D')).xyz
	mobile_end = end.select(lambda atom: atom.chain in ('A-2', 'B-2')).xyz
	dimer_rotation = morph.proper_rotation(mobile_start, mobile_end)
	if dimer_rotation is None:
		raise ValueError('The moving dimer cannot be compared across endpoints')
	dimer_turn = numpy.degrees(scipy.spatial.transform.Rotation.from_matrix(dimer_rotation).magnitude())
	contacts = []
	for index, (label, _, pair) in enumerate(CONTACTS):
		contacts.append({'label': label, 'deoxy_author_atoms': pair,
			'oxy_author_atoms': (pair[0], ('B-2', *pair[1][1:])),
			'deoxy_angstrom': distances[0][index], 'oxy_angstrom': distances[1][index]})
	hemes = [ligand_counts(atoms, 'HEM') for atoms in main_endpoints]
	oxygens = [ligand_counts(atoms, 'OXY') for atoms in main_endpoints]
	if sorted(hemes[0].values()) != [43] * 4 or sorted(hemes[1].values()) != [43] * 4:
		raise ValueError('Each tetramer needs four complete 43-heavy-atom hemes')
	if oxygens[0] or sorted(oxygens[1].values()) != [2] * 4:
		raise ValueError('Only the oxy tetramer should carry four pairs of oxygen atoms')
	bound = main_endpoints[1]
	fe_oxygen_distances = {}
	for chain in oxygens[1]:
		iron = bound.point(lambda atom: atom.chain == chain and atom.component == 'HEM' and atom.name == 'FE')
		nearest = bound.point(lambda atom: atom.chain == chain and atom.component == 'OXY' and atom.name == 'O1')
		fe_oxygen_distances[chain] = distance(iron, nearest)
	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest,
			'deposit': f'https://www.rcsb.org/structure/{atoms.source.name[:4]}'}
			for atoms in (deoxy, oxy)],
		'registration': {
			'fixed': '2DN2 asymmetric unit, the complete deoxy tetramer',
			'moving': '2DN1 biological assembly 1, expanded by the wwPDB',
			'oxy_to_deoxy_author_chains': {'A': 'A', 'B': 'B', 'A-2': 'C', 'B-2': 'D'},
			'fit': 'Proper Kabsch fit on the matched A/B C-alpha positions',
			'anchor_sites': anchor_count, 'rotation_row_vector': fit.rotation.tolist(),
			'translation_angstrom': fit.translation.tolist(),
		},
		'metrics': {
			'reference_dimer_rmsd_angstrom': fit.rmsd,
			'moving_dimer_ca_rms_displacement_angstrom': landmarks.rmsd(mobile_start, mobile_end),
			'moving_dimer_ca_best_fit_turn_degrees': float(dimer_turn),
			'moving_dimer_ca_centroid_displacement_angstrom': distance(
				mobile_start.mean(axis=0), mobile_end.mean(axis=0)),
			'contacts': contacts, 'heme_atoms_by_author_chain': hemes,
			'bound_oxygen_atoms_by_author_chain': oxygens,
			'oxy_heme_fe_to_o1_angstrom_by_author_chain': fe_oxygen_distances,
			'displayed_endpoint_ca_sites': [sum(ca(atom) for atom in panel.atoms)
				for panel in main_endpoints], 'matched_ca_sites': len(start.atoms),
		},
		'choice': 'Axial camera along the fitted C/D rotation axis. The magnified inset pivots '
			'63 degrees from that sightline to separate two distance guides at the alpha1/beta2 interface.',
		'omissions': {
			'whole_view': 'Non-C-alpha globin atoms, water, and deposition additives',
			'water_counts': [sum(atom.component == 'HOH' for atom in panel.atoms)
				for panel in (deoxy, oxy)],
			'oxy_methylbenzene_heavy_atoms': sum(atom.component == 'MBN' for atom in oxy.atoms),
			'inset': 'Selected Tyr42/Asp94 and Asp99/Asn102 side chains and nearby C-alpha context',
			'interlude': 'Four unmatched deoxy Val1 C-alpha sites and eight oxy-only OXY atoms',
		},
		'authorship': {
			'holds': 'Deposited coordinates after one rigid registration of the oxy tetramer',
			'hemes': 'A second native heme/OXY exposure in the same projection reveals buried sites',
			'guide_spans': 'Orthographic projection of the specified heavy-atom pairs. '
				'Displayed values are endpoint three-dimensional separations.',
			'interlude': 'Illustrative, relaxed chainwise C-alpha interpolation; heme and inset atoms '
				'are interpolated linearly between matched measured sites. Bound O2 appears at the '
				'oxy hold. Playback represents a structural comparison without a binding order, '
				'kinetics, or inferred pathway.',
		},
	}
	return evidence


#============================================
def lesson() -> study.Study:
	"""Build the experimental holds and illustrative hemoglobin comparison."""
	deoxy = landmarks.read('2DN2')
	oxy = landmarks.read('2DN1', assembly=True)
	deoxy_ca, oxy_ca = deoxy.select(ca).match(oxy.select(ca), residue_key)
	fixed = deoxy_ca.select(lambda atom: atom.chain in ('A', 'B'))
	moving = oxy_ca.select(lambda atom: atom.chain in ('A', 'B'))
	fit = landmarks.fit(oxy, moving_anchors=moving, fixed_anchors=fixed)
	oxy_aligned = fit.atoms
	main_endpoints = tuple(atoms.select(lambda atom: ca(atom) or atom.component in ('HEM', 'OXY'))
		for atoms in (deoxy, oxy_aligned))
	inset_endpoints = tuple(atoms.select(is_inset) for atoms in (deoxy, oxy_aligned))
	start, end = deoxy_ca.match(oxy_aligned.select(ca), residue_key)
	path = morph.Path(start.xyz, end.xyz, tuple(residue_key(atom) for atom in start.atoms))
	main_start, main_end = main_endpoints[0].match(main_endpoints[1], atom_key)
	inset_start, inset_end = inset_endpoints[0].match(inset_endpoints[1], atom_key)
	ca_rows = numpy.array([index for index, atom in enumerate(main_start.atoms) if ca(atom)])
	distances = tuple(tuple(distance(*contact_points(atoms, pair)) for _, _, pair in CONTACTS)
		for atoms in inset_endpoints)
	evidence = evidence_for(deoxy, oxy, fit, len(fixed.atoms), start, end, main_endpoints, distances)
	turn = evidence['metrics']['moving_dimer_ca_best_fit_turn_degrees']
	metadata = (
		('Deoxyhemoglobin', '2DN2', 'Tyr42 and Asp99 are close where the two dimers meet.'),
		('Oxyhemoglobin', '2DN1 \u00b7 assembly 1',
			f'The gold dimer turns about {turn:.0f}\u00b0, and Asp94 and Asn102 come together.'),
	)
	states = tuple(study.State(name, source, caption,
		f'Tyr42\u2013Asp99  {values[0]:.1f} \u00c5     \u00b7     Asp94\u2013Asn102  {values[1]:.1f} \u00c5',
		main_panel(main), inset_panel(inset))
		for (name, source, caption), values, main, inset in zip(
			metadata, distances, main_endpoints, inset_endpoints, strict=True))

	def interpolate(progress: float) -> study.State:
		"""Move corresponding sites and reserve O2 and distances for the experimental holds."""
		if progress == 0:
			return states[0]
		if progress == 1:
			return states[1]
		coordinates = (1 - progress) * main_start.xyz + progress * main_end.xyz
		coordinates[ca_rows] = path.coordinates(progress)
		main = main_panel(main_start.moved(coordinates))
		inset = inset_panel(inset_start.moved((1 - progress) * inset_start.xyz + progress * inset_end.xyz))
		state = study.State('Illustrated shift', 'Endpoint interpolation',
			'Follow the gold dimer as it shifts against the teal reference.',
			'Guides follow interpolated side chains.', main, inset)
		return state

	result = study.Study('hemoglobin', 'Hemoglobin',
		'When oxygen binds, which contact opens and which comes together?',
		'Contacts between the dimers', AXIAL_VIEW, states, evidence,
		inset_angles=INTERFACE_VIEW, interpolate=interpolate)
	return result


#============================================
def main() -> None:
	"""Build the complete hemoglobin lesson with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
