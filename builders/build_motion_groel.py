#!/usr/bin/env python3
"""Compare the two concurrently deposited GroEL chambers in a fixed camera."""

# PIP3 modules
import numpy
import scipy.spatial.transform

# Local modules
import protein_animator.cli
import protein_animator.landmarks as landmarks
import protein_animator.morph as morph
import protein_animator.study as study
import protein_animator.study_delivery as study_delivery


TRANS_TO_CIS = dict(zip('IJKLMNH', 'AGFEDCB', strict=True))
SIDE_CHAINS = ('IJKL', 'AGFE')
CAP_CHAINS = tuple('OPQRSTU')
MARKERS = (234, 237)
APICAL_RANGE = (191, 376)
BACK = '#438E99'
BASE = '#37677D'
APICAL = '#E48135'
MARK = '#7B242F'
CAP = '#6863A0'
ADP = '#AC2C6A'
MAGNESIUM = '#75CB8F'
OMIT = {'selector': {}, 'omit': True}


#============================================
def ca(atom: landmarks.Atom) -> bool:
	"""Select the observed protein C-alpha sites."""
	return atom.polymer and atom.name == 'CA'


#============================================
def apical(atom: landmarks.Atom) -> bool:
	"""Select the apical domain of a GroEL C-alpha trace."""
	return ca(atom) and APICAL_RANGE[0] <= atom.number <= APICAL_RANGE[1]


#============================================
def equatorial(atom: landmarks.Atom) -> bool:
	"""Select the equatorial landmarks used in the common base fit."""
	return ca(atom) and (6 <= atom.number <= 133 or 409 <= atom.number <= 523)


#============================================
def site_key(atom: landmarks.Atom) -> tuple[str, int, str, str]:
	"""Identify a homologous GroEL site in the verified cyclic correspondence."""
	chain = TRANS_TO_CIS.get(atom.chain, atom.chain)
	return chain, atom.number, atom.insert, atom.component


#============================================
def marker(atoms: landmarks.Atoms, chain: str) -> numpy.ndarray:
	"""Return the midpoint of the deposited Leu234 and Leu237 C-alpha sites."""
	points = [atoms.point(lambda atom: ca(atom) and atom.chain == chain
		and atom.number == number and atom.component == 'LEU') for number in MARKERS]
	return numpy.mean(points, axis=0)


#============================================
def bound(atom: landmarks.Atom) -> bool:
	"""Select ADP or its magnesium ion at the verified cis author positions."""
	return (not atom.polymer and atom.chain in TRANS_TO_CIS.values()
		and (atom.number, atom.component) in ((1, 'ADP'), (550, 'MG')))


#============================================
def register_rings(trans: landmarks.Atoms, cis: landmarks.Atoms,
) -> tuple[landmarks.Atoms, landmarks.Atoms, dict]:
	"""Register the full rings by their bases, then put cis outward up in both views."""
	moving, fixed = trans.select(equatorial).match(cis.select(equatorial), site_key)
	if len(moving.atoms) != 1701:
		raise ValueError('The 1AON equatorial fit needs 243 corresponding sites per subunit')
	fit = landmarks.fit(trans, moving_anchors=moving, fixed_anchors=fixed)
	origin = fixed.xyz.mean(axis=0)
	trans_origin = moving.xyz.mean(axis=0)
	vertical = origin - trans_origin
	vertical /= numpy.linalg.norm(vertical)
	right = fixed.select(lambda atom: atom.chain == 'A').xyz.mean(axis=0) - origin
	right -= (right @ vertical) * vertical
	right /= numpy.linalg.norm(right)
	basis = numpy.column_stack((right, numpy.cross(vertical, right), vertical))
	if not numpy.isclose(numpy.linalg.det(basis), 1):
		raise ValueError('The GroEL display basis must preserve handedness')
	registration = {
		'trans_to_cis_author_chains': TRANS_TO_CIS,
		'anchor_sites': len(moving.atoms),
		'anchor_ranges': ((6, 133), (409, 523)),
		'base_fit_rmsd_angstrom': fit.rmsd,
		'rotation_row_vector': fit.rotation.tolist(),
		'translation_angstrom': fit.translation.tolist(),
		'cis_equatorial_origin_angstrom': origin.tolist(),
		'display_basis_row_vector': basis.tolist(),
	}
	trans_view = fit.atoms.moved((fit.atoms.xyz - origin) @ basis)
	cis_view = cis.moved((cis.xyz - origin) @ basis)
	return trans_view, cis_view, registration


#============================================
def clearance(atoms: landmarks.Atoms) -> float:
	"""Measure a centered clearance diameter in the plane 40 A above the base."""
	vdw = {'C': 1.70, 'N': 1.55, 'O': 1.52, 'S': 1.80}
	groel = atoms.select(lambda atom: atom.polymer and atom.chain not in CAP_CHAINS)
	radii = numpy.array([vdw[atom.element] for atom in groel.atoms])
	vertical = abs(groel.xyz[:, 2] - 40)
	section = vertical < radii
	surface = numpy.linalg.norm(groel.xyz[section, :2], axis=1) - numpy.sqrt(
		radii[section] ** 2 - vertical[section] ** 2)
	diameter = float(2 * surface.min())
	return diameter


#============================================
def apical_rules(chain: str) -> list[dict]:
	"""Give one apical domain and the two Leu markers a shared visual key."""
	markers = [study.paint(MARK, 3.1, chain=chain, start=site, end=site,
		kind='polymer', atom_name='CA') for site in MARKERS]
	rules = [*markers, study.paint(APICAL, 2.65, chain=chain, start=APICAL_RANGE[0],
		end=APICAL_RANGE[1], kind='polymer', atom_name='CA')]
	return rules


#============================================
def side_panel(atoms: landmarks.Atoms, chain: str, capped: bool = False) -> study.Panel:
	"""Keep the same four homologous chains in a near-side cutaway."""
	focus = apical_rules(chain)
	pins = [study.Pin('Leu234/237', marker(atoms, chain), (.87, .38), MARK)]
	context = [study.paint(BASE, 2.65, start=begin, end=end, kind='polymer', atom_name='CA')
		for begin, end in ((2, 133), (409, 525))]
	if capped:
		cap = atoms.select(lambda atom: atom.chain in CAP_CHAINS)
		cap_point = cap.xyz[numpy.argmin(cap.xyz[:, 0])]
		mg = atoms.point(lambda atom: atom.chain == 'E' and atom.component == 'MG')
		pins.extend((study.Pin('GroES cap', cap_point, (.14, .16), CAP),
			study.Pin('ADP + Mg', mg, (.09, .62), ADP)))
		focus[:0] = [study.paint(ADP, 1.22, residue_name='ADP'),
			study.paint(MAGNESIUM, 1.75, residue_name='MG')]
		context[:0] = [study.paint(CAP, 2.65, chain=cap_chain, kind='polymer', atom_name='CA')
			for cap_chain in CAP_CHAINS]
	rules = [*focus, *context, study.paint(BACK, 2.65, kind='polymer', atom_name='CA'), OMIT]
	panel = study.Panel(atoms, rules, pins=tuple(pins), focus=focus, wash=.48)
	return panel


#============================================
def axial_panel(atoms: landmarks.Atoms, chain: str) -> study.Panel:
	"""Look through the ring of seven apical domains, with cap and base removed."""
	selected = atoms.select(apical)
	focus = apical_rules(chain)
	# Preserve the complete ring as a readable silhouette during the main-panel exposure.
	rules = [*focus, study.paint(BACK, 2.55, kind='polymer', atom_name='CA'), OMIT]
	panel = study.Panel(selected, rules)
	return panel


#============================================
def evidence_for(trans: landmarks.Atoms, cis: landmarks.Atoms, registration: dict,
	start: landmarks.Atoms, end: landmarks.Atoms,
) -> dict:
	"""Describe measured geometry and the visual selections used to compare it."""
	first = start.select(lambda atom: atom.chain == 'I' and apical(atom))
	last = end.select(lambda atom: atom.chain == 'A' and apical(atom))
	turn = morph.proper_rotation(first.xyz, last.xyz)
	if turn is None:
		raise ValueError('The illustrated apical patch must have a measurable orientation')
	angle = numpy.degrees(scipy.spatial.transform.Rotation.from_matrix(turn).magnitude())
	first_marker = marker(start, 'I')
	last_marker = marker(end, 'A')
	evidence = {
		'input': {'file': cis.source.name, 'sha256': cis.digest,
			'deposit': 'https://www.rcsb.org/structure/1AON',
			'study': 'https://doi.org/10.1038/41944'},
		'interpretation': 'The uncapped trans and GroES-capped cis rings coexist in one '
			'3.0 A crystallographic model. The apical domains sit higher and turn outward in cis. '
			'The primary study reports an approximately twofold chamber volume increase.',
		'registration': registration,
		'measurements': {
			'matched_ca_sites': len(start.atoms),
			'highlighted_chains_trans_cis': ('I', 'A'),
			'highlighted_apical_fit_turn_degrees': float(angle),
			'leu234_leu237_midpoints_angstrom_trans_cis': [first_marker.tolist(), last_marker.tolist()],
			'leu234_leu237_rise_angstrom': float(last_marker[2] - first_marker[2]),
			'clearance_at_height_40_angstrom_trans_cis': [clearance(trans), clearance(cis)],
			'clearance_method': 'Centered diameter to the nearest modeled GroEL heavy-atom '
				'van der Waals boundary in the section 40 angstrom above the aligned base.',
		},
		'omissions': {
			'protein_sites': 'C-alpha depiction of observed GroEL 2-525 and GroES 1-97. '
				'GroEL residues 526-548 are unobserved. No client peptide is modeled.',
			'side_view': 'Near-side cutaway preserves four homologous GroEL chains in both '
				'states. The cis hold shows all seven GroES chains and the retained four ADP/Mg sites.',
			'side_groel_chains_trans_cis': SIDE_CHAINS,
			'cis_adp_mg_displayed': SIDE_CHAINS[1],
			'axial_view': 'Apical C-alpha traces of all seven GroEL subunits, omitting '
				'the base, intermediate domains, GroES and cofactors to expose the rim.',
		},
		'authorship': 'A domain-split, relaxed interpolation of corresponding GroEL C-alpha '
			'coordinates illustrates geometric differences. GroES and ADP/Mg appear at their '
			'verified deposited coordinates on the cis hold only. The comparison gives no '
			'time order, kinetics, cap binding pathway or client folding.',
	}
	return evidence


#============================================
def lesson() -> study.Study:
	"""Build the deposited ring holds and the explicitly illustrated comparison."""
	deposit = landmarks.read('1AON')
	trans = deposit.select(lambda atom: atom.chain in TRANS_TO_CIS and atom.polymer)
	cis = deposit.select(lambda atom: atom.chain in TRANS_TO_CIS.values()
		or atom.chain in CAP_CHAINS)
	for chain in TRANS_TO_CIS.values():
		cofactors = cis.select(lambda atom: atom.chain == chain and bound(atom))
		if [sum(atom.component == comp for atom in cofactors.atoms) for comp in ('ADP', 'MG')] != [27, 1]:
			raise ValueError(f'Expected one ADP and one Mg site at cis chain {chain}')
	for chain in CAP_CHAINS:
		if sum(atom.chain == chain and ca(atom) for atom in cis.atoms) != 97:
			raise ValueError(f'Expected 97 GroES alpha carbons on chain {chain}')
	trans, cis, registration = register_rings(trans, cis)
	trans_ring = trans.select(ca)
	cis_ring = cis.select(lambda atom: ca(atom) and atom.chain in TRANS_TO_CIS.values())
	start, end = trans_ring.match(cis_ring, site_key)
	if len(start.atoms) != len(trans_ring.atoms) or len(end.atoms) != len(cis_ring.atoms):
		raise ValueError('The two 1AON GroEL C-alpha traces need one-to-one correspondence')
	splits = tuple((''.join(TRANS_TO_CIS.values()), site) for site in (134, 191, 377, 409))
	path = morph.Path(start.xyz, end.xyz, tuple(site_key(atom) for atom in start.atoms), splits)
	trans_side = start.select(lambda atom: atom.chain in SIDE_CHAINS[0])
	cis_side = cis.select(lambda atom: (ca(atom) and atom.chain in CAP_CHAINS)
		or (atom.chain in SIDE_CHAINS[1] and (ca(atom) or bound(atom))))
	evidence = evidence_for(trans, cis, registration, start, end)
	rise = evidence['measurements']['leu234_leu237_rise_angstrom']
	states = (
		study.State('Uncapped trans ring', '1AON \u00b7 side cutaway',
			'The orange apical domain tilts inward in the uncapped ring.',
			'Look down the axis through the apical ring.',
			side_panel(trans_side, 'I'), axial_panel(start, 'I')),
		study.State('GroES-capped cis ring', '1AON \u00b7 side cutaway',
			f'The capped chamber is roomier. The Leu234/237 marker sits {rise:.1f} \u00c5 higher.',
			'GroES is hidden here to expose the wider apical rim.',
			side_panel(cis_side, 'A', capped=True), axial_panel(end, 'A')),
	)

	def interpolate(progress: float) -> study.State:
		"""Move homologous ring sites while keeping only the measured cap at the cis hold."""
		if progress == 0:
			return states[0]
		if progress == 1:
			return states[1]
		pose = start.moved(path.coordinates(progress))
		side = pose.select(lambda atom: atom.chain in SIDE_CHAINS[0])
		state = study.State('Illustrated ring comparison', 'Endpoint interpolation',
			'This interpolation connects the shapes of two rings from the same complex.',
			'Follow the orange patch outward as the opening widens.',
			side_panel(side, 'I'), axial_panel(pose, 'I'))
		return state

	result = study.Study('groel', 'GroEL and its folding chamber',
		'Which chamber has more room inside, the open one or the one with the lid?',
		'Apical ring from above', study.angles((0, -1, 0), (0, 0, 1)), states, evidence,
		inset_angles=study.angles((0, 0, 1), (0, 1, 0)), interpolate=interpolate)
	return result


#============================================
def main() -> None:
	"""Build the complete GroEL classroom study with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
