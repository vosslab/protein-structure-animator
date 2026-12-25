#!/usr/bin/env python3
"""Compare Ca-loaded SERCA and an E2P mimic across the same membrane."""

# PIP3 modules
import numpy

# Local modules
import protein_animator.cli
import protein_animator.landmarks as landmarks
import protein_animator.study as study
import protein_animator.study_delivery as study_delivery


ANCHORS = {'M7': (832, 851), 'M8': (899, 915), 'M9': (932, 950), 'M10': (968, 987)}
M4 = (289, 329)
SITE_SEGMENTS = ((86, 94), M4, (765, 775), (792, 806), (904, 912))
# Domain assignments from the structural comparison cited in the lesson evidence.
DOMAIN_RANGES = {'A': ((1, 40), (115, 241)), 'N': ((357, 602),),
	'P': ((300, 356), (603, 738))}
DOMAIN_PAINT = {'A': '#B95779', 'N': '#537DC3', 'P': '#398F91'}
DOMAIN_INK = {'A': '#802C50', 'N': '#244981', 'P': '#226365'}
DOMAIN_PINS = {'A': (225, 'THR', (.79, .31)), 'N': (487, 'PHE', (.20, .14)),
	'P': (685, 'SER', (.17, .41))}
# PDBTM 1su4.xml, MEMBRANE/ROWZ and MEMBRANE/REGION.
MEMBRANE_NORMAL = (-0.09852159, 0.23555070, 0.96685541)
MEMBRANE_OFFSET = 0.50233889
MEMBRANE_HALF_WIDTH = 13.5
TOWARD_VIEWER = (0.32122744, -0.91204368, 0.25492991)
# The local view turns 98 degrees around the same membrane normal.
INSET_TOWARD_VIEWER = (0.88799092, 0.45936156, -0.02142684)
M4_PAINT = '#E49442'
M4_INK = '#87441B'
CA_PAINT = '#1BC94F'
CA_INK = '#146136'
MG_PAINT = '#A568E3'
MG_INK = '#633199'
OMIT = {'selector': {}, 'omit': True}


#============================================
def ca(atom: landmarks.Atom) -> bool:
	"""Identify a backbone site on the SERCA1a monomer."""
	return atom.polymer and atom.chain == 'A' and atom.name == 'CA'


#============================================
def anchor(atom: landmarks.Atom) -> bool:
	"""Select the common M7 through M10 membrane spans."""
	return ca(atom) and any(first <= atom.number <= last for first, last in ANCHORS.values())


#============================================
def backbone_point(atoms: landmarks.Atoms, number: int, component: str) -> numpy.ndarray:
	"""Return one specified landmark C-alpha coordinate."""
	point = atoms.point(lambda atom: ca(atom) and atom.number == number and atom.component == component)
	return point


#============================================
def membrane(project: study.Project, size: tuple[int, int]) -> str:
	"""Draw the registered TMDET slab as an understated bilayer cross-section."""
	width, _ = size
	normal = numpy.array(MEMBRANE_NORMAL)
	# Solve h = +/-13.5 for a point on each plane in the shared 1SU4 frame.
	positive = (MEMBRANE_HALF_WIDTH - MEMBRANE_OFFSET) * normal / (normal @ normal)
	negative = (-MEMBRANE_HALF_WIDTH - MEMBRANE_OFFSET) * normal / (normal @ normal)
	_, top = project(positive)
	_, bottom = project(negative)
	slab = bottom - top
	band_left = width * .035
	band_width = width - 2 * band_left
	lipid_step = slab * .20
	lipid_depth = slab * .37
	label_x = width * .13
	fragment = f'''
		<defs>
			<linearGradient id="serca-edge" gradientUnits="userSpaceOnUse"
					x1="{band_left}" x2="{band_left + band_width}">
				<stop offset="0" stop-color="white" stop-opacity="0"/>
				<stop offset=".12" stop-color="white"/>
				<stop offset=".88" stop-color="white"/>
				<stop offset="1" stop-color="white" stop-opacity="0"/>
			</linearGradient>
			<mask id="serca-fade" maskUnits="userSpaceOnUse" x="0" y="{top - 4}"
					width="{width}" height="{slab + 8}">
				<rect x="{band_left}" y="{top - 4}" width="{band_width}"
					height="{slab + 8}" fill="url(#serca-edge)"/>
			</mask>
			<pattern id="serca-lipid" patternUnits="userSpaceOnUse"
					x="0" y="-4" width="{lipid_step}" height="{lipid_depth + 4}">
				<path d="M 7 6 q -2 9 1 {lipid_depth - 3}
						M 11 6 q 3 9 0 {lipid_depth - 3}"
				fill="none" stroke="#709A99" stroke-width="1.5" opacity=".56"/>
				<circle cx="9" cy="4" r="3.25" fill="#F3F9F8" stroke="#668F8F" stroke-width="1.6"/>
			</pattern>
		</defs>
		<g mask="url(#serca-fade)">
			<rect x="{band_left}" y="{top}" width="{band_width}" height="{slab}" fill="#E0F0EE"/>
			<path d="M {band_left} {top} h {band_width} M {band_left} {bottom} h {band_width}"
				fill="none" stroke="#83A6A5" stroke-width="1.5"/>
			<g transform="translate(0 {top})" opacity=".82">
				<rect x="{band_left}" y="-4" width="{band_width}" height="{lipid_depth + 4}"
					fill="url(#serca-lipid)"/>
			</g>
			<g transform="translate(0 {bottom}) scale(1 -1)" opacity=".82">
				<rect x="{band_left}" y="-4" width="{band_width}" height="{lipid_depth + 4}"
					fill="url(#serca-lipid)"/>
			</g>
		</g>
		<g text-anchor="middle" fill="#355D61" font-size="27" font-weight="600"
				font-family="Atkinson Hyperlegible Next, sans-serif">
			<text x="{label_x}" y="{top - 15}">Cytosol</text>
			<text x="{label_x}" y="{bottom + 36}">SR lumen</text>
		</g>'''
	return fragment


#============================================
def ion_rules(radius: float) -> list[dict]:
	"""Color chemical elements explicitly, including Ca versus the C-alpha atom name."""
	rules = [
		study.paint(CA_PAINT, radius, chain='A', start=995, end=996,
			kind='hetero', residue_name='CA', element='CA'),
		study.paint(MG_PAINT, radius, chain='A', start=997, end=997,
			kind='hetero', residue_name='MG', element='MG'),
	]
	return rules


#============================================
def ion(atom: landmarks.Atom) -> bool:
	"""Select two transport-site calcium atoms or the luminal magnesium."""
	return not atom.polymer and (atom.chain, atom.number, atom.component, atom.element) in {
		('A', 995, 'CA', 'CA'), ('A', 996, 'CA', 'CA'), ('A', 997, 'MG', 'MG')}


#============================================
def site_trace(atom: landmarks.Atom) -> bool:
	"""Keep M4 and short C-alpha traces around the transport site."""
	return ion(atom) or (ca(atom) and any(first <= atom.number <= last for first, last in SITE_SEGMENTS))


#============================================
def overview(atoms: landmarks.Atoms) -> study.Panel:
	"""Keep the A, N and P domain markers visible over the membrane comparison."""
	selected = atoms.select(lambda atom: ca(atom) or ion(atom))
	focus = [
		*ion_rules(2.85),
		study.paint(M4_PAINT, 2.95, chain='A', start=M4[0], end=M4[1], kind='polymer'),
		*(study.paint(DOMAIN_PAINT[domain], 2.65, chain='A', start=first, end=last, kind='polymer')
			for domain, ranges in DOMAIN_RANGES.items() for first, last in ranges),
	]
	context = [
		*(study.paint('#416B8B', 2.65, chain='A', start=first, end=last, kind='polymer')
			for first, last in ANCHORS.values()),
		study.paint('#668DA0', 2.62, chain='A', kind='polymer'),
	]
	pins = tuple(study.Pin(f'{domain} domain', backbone_point(selected, number, component), label,
		DOMAIN_INK[domain]) for domain, (number, component, label) in DOMAIN_PINS.items())
	pins += (study.Pin('M4', backbone_point(selected, 294, 'TYR'), (.77, .68), M4_INK),)
	panel = study.Panel(selected, [*focus, *context, OMIT], pins=pins, focus=focus,
		wash=.30, backdrop=membrane)
	return panel


#============================================
def detail(atoms: landmarks.Atoms, loaded: bool) -> study.Panel:
	"""Expose deposited metal centers and the landmark on the luminal part of M4."""
	selected = atoms.select(site_trace)
	focus = [
		*ion_rules(2.2),
		study.paint('#CE6C27', 2.18, chain='A', start=309, end=309, kind='polymer'),
		study.paint(M4_PAINT, 2.04, chain='A', start=M4[0], end=M4[1], kind='polymer'),
	]
	pins = (study.Pin('Glu309', backbone_point(selected, 309, 'GLU'), (.79, .37), M4_INK),)
	if loaded:
		site_ii = selected.point(lambda atom: ion(atom) and atom.number == 995)
		site_i = selected.point(lambda atom: ion(atom) and atom.number == 996)
		pins += (
			study.Pin('Site I Ca\u00b2\u207a', site_i, (.78, .73), CA_INK),
			study.Pin('Site II Ca\u00b2\u207a', site_ii, (.20, .53), CA_INK),
		)
	else:
		luminal = selected.point(lambda atom: ion(atom) and atom.number == 997)
		pins += (study.Pin('Mg\u00b2\u207a', luminal, (.20, .67), MG_INK),)
	context = study.paint('#8EA7B9', 1.0, chain='A', kind='polymer')
	panel = study.Panel(selected, [*focus, context, OMIT], pins=pins, focus=focus, wash=.70)
	return panel


#============================================
def validate_inputs(loaded: landmarks.Atoms, mimic: landmarks.Atoms) -> None:
	"""Require the audited monomer trace and distinguish the three assigned metal sites."""
	for atoms, metals in ((loaded, {(995, 'CA', 'B'), (996, 'CA', 'C')}),
		(mimic, {(996, 'MG', 'C'), (997, 'MG', 'D')})):
		backbone = atoms.select(ca)
		if {atom.chain for atom in atoms.atoms if atom.polymer} != {'A'} or sorted(
			atom.number for atom in backbone.atoms) != list(range(1, 995)):
			raise ValueError(f'Expected the complete chain A monomer trace in {atoms.source.name}')
		if any(atom.alt or atom.insert or atom.label != 'A' or atom.position != atom.number
			for atom in backbone.atoms):
			raise ValueError(f'Unexpected chain A backbone numbering or alternate in {atoms.source.name}')
		metal_rows = [(atom.number, atom.component, atom.label) for atom in atoms.atoms
			if not atom.polymer and atom.element in ('CA', 'MG')]
		if len(metal_rows) != 2 or set(metal_rows) != metals:
			raise ValueError(f'Unexpected deposited calcium or magnesium assignment in {atoms.source.name}')


#============================================
def measure(loaded: landmarks.Atoms, fit: landmarks.Registration, anchor_count: int) -> dict:
	"""Record the measured metal separation, domain landmarks and M4 shift."""
	mimic = fit.atoms
	glu_shift = backbone_point(mimic, 309, 'GLU') - backbone_point(loaded, 309, 'GLU')
	ca_centers = loaded.select(ion).xyz
	ca_separation = numpy.linalg.norm(ca_centers[0] - ca_centers[1])
	ap_separation = [
		float(numpy.linalg.norm(backbone_point(atoms, 181, 'THR') - backbone_point(atoms, 351, 'ASP')))
		for atoms in (loaded, mimic)]
	metrics = {
		'fit': {'anchor_sites': anchor_count, 'author_chain': 'A', 'ranges': ANCHORS,
			'rmsd_angstrom': fit.rmsd, 'rotation_row_vector': fit.rotation.tolist(),
			'translation_angstrom': fit.translation.tolist()},
		'calcium_separation_angstrom': float(ca_separation),
		'glu309_ca_shift_angstrom': float(numpy.linalg.norm(glu_shift)),
		'glu309_ca_toward_lumen_angstrom': -float(glu_shift @ MEMBRANE_NORMAL),
		'thr181_ca_to_asp351_ca_angstrom': ap_separation,
	}
	return metrics


#============================================
def lesson() -> study.Study:
	"""Build two rigidly registered experimental holds and their teaching annotations."""
	loaded = landmarks.read('1SU4')
	mimic = landmarks.read('3B9B')
	validate_inputs(loaded, mimic)
	fixed, moving = loaded.select(anchor).match(mimic.select(anchor), lambda atom: atom.residue)
	if len(fixed.atoms) != 76:
		raise ValueError('Expected all 76 corresponding M7-M10 anchor sites')
	fit = landmarks.fit(mimic, moving_anchors=moving, fixed_anchors=fixed)
	aligned = fit.atoms
	metrics = measure(loaded, fit, len(fixed.atoms))
	ca_spacing = metrics['calcium_separation_angstrom']
	lumen_shift = metrics['glu309_ca_toward_lumen_angstrom']
	states = (
		study.State('Two calcium ions bound', '1SU4 \u00b7 E1', 'Two Ca\u00b2\u207a ions occupy the transport sites.',
			f'The Ca\u00b2\u207a centers are {ca_spacing:.1f} \u00c5 apart.', overview(loaded), detail(loaded, True)),
		study.State('Exit faces the SR lumen', '3B9B \u00b7 E2P mimic',
			'M4 changes position as the exit opens toward the SR lumen.',
			f'Glu309 C\u03b1 shifts {lumen_shift:.1f} \u00c5 toward the SR lumen.',
			overview(aligned), detail(aligned, False)),
	)
	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest,
			'deposit': f'https://www.rcsb.org/structure/{atoms.source.stem}'} for atoms in (loaded, mimic)],
		'identity': 'Rabbit skeletal muscle SERCA1a monomer, biological assembly 1, identity operation.',
		'references': ['https://pubmed.ncbi.nlm.nih.gov/10864315/', 'https://doi.org/10.1038/nature06418',
			'https://pmc.ncbi.nlm.nih.gov/articles/PMC7313052/'],
		'registration': '3B9B fitted to 1SU4 on the paired M7-M10 C-alpha sites.',
		'membrane': {'method': 'PDBTM TMDET slab in the fixed 1SU4 frame',
			'url': 'https://pdbtm.unitmp.org/api/v1/entry/1su4.xml',
			'normal_toward_cytosol': MEMBRANE_NORMAL, 'height_offset_angstrom': MEMBRANE_OFFSET,
			'boundary_heights_angstrom': [-MEMBRANE_HALF_WIDTH, MEMBRANE_HALF_WIDTH],
			'art': 'Authored cross-section, edge-on to the fixed slab. Lipids are schematic.'},
		'selections': {'main': 'Entire chain A C-alpha trace and selected ions.', 'm4_author_range': M4,
			'domain_author_ranges': DOMAIN_RANGES, 'domain_color_priority': 'M4 precedes P on overlap.',
			'domain_pin_author_ca': {domain: pin[0] for domain, pin in DOMAIN_PINS.items()},
			'inset_ca_ranges': SITE_SEGMENTS,
			'inset_view': 'Fixed 98-degree turn about the membrane normal from the overview.',
			'inset_style': 'The neighboring C-alpha traces use smaller spheres and fade during the holds.',
			'ion_pins': {'1SU4': ['A:995 CA, site II', 'A:996 CA, site I'],
				'3B9B': ['A:997 MG, luminal exit region']}},
		'omissions': {'both': 'Protein atoms other than C-alpha, all waters and sodium.',
			'3B9B': 'Catalytic Mg A:996, BeF3 mimic A:998, and zero-occupancy Ala87 carbonyl C.',
			'inset': 'All C-alpha atoms outside the selected local segments.'},
		'metrics': metrics,
		'interpretation': 'The E2P mimic shows lumen-facing access. The registered deposits bracket '
			'multiple steps and skip the occluded E1 phosphoenzyme. No ion transit is depicted.',
	}
	camera = study.angles(TOWARD_VIEWER, MEMBRANE_NORMAL)
	inset_camera = study.angles(INSET_TOWARD_VIEWER, MEMBRANE_NORMAL)
	result = study.Study('serca', 'SERCA switches calcium access',
		'Which side of the membrane gains access to the calcium sites?',
		'M4 at the transport sites', camera, states, evidence, inset_angles=inset_camera)
	return result


#============================================
def main() -> None:
	"""Build the complete SERCA lesson with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
