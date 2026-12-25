#!/usr/bin/env python3
"""Compare three deposited poses of human uracil-DNA glycosylase."""

# PIP3 modules
import numpy

# Local modules
import protein_animator.cli
import protein_animator.study as study
import protein_animator.inputs as inputs
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


DEPOSITS = ('1AKZ', '1EMH', '1EMJ')
CORE = ((139, 143), (200, 204), (241, 245), (262, 266))
LOOPS = ((144, 148), (268, 276))
RING = ('N1', 'C2', 'N3', 'C4', 'C5', 'C6')
BASE_ATOMS = (*RING, 'O2', 'O4')
ASP = ('A', 145, 'CA')
HIS = ('A', 268, 'CA')
SUGAR = ('B', 5, "C1'")
ATTACHED = ('B', 5, 'C5')
DETACHED = ('A', 55, 'N1')
FLANKS = ((('B', 4, "O3'"), ('B', 5, 'P')), (('B', 5, "O3'"), ('B', 6, 'P')))
FLANK_ATOMS = {4: ("C4'", "C3'", "O3'"),
	6: ('P', 'OP1', 'OP2', "O5'", "C5'", "C4'", "C3'", "O3'")}
PROTEIN = '#607F96'
ASP_COLOR = '#C54C29'
HIS_COLOR = '#087B70'
BACKBONE = '#A87924'
BACKBONE_BOND = '#80571F'
COMPLEMENT = '#777BA4'
BASE = '#AA255C'
BASE_BOND = '#822047'
OMIT = {'selector': {}, 'omit': True}
Site = tuple[str, int, str]


#============================================
def is_ca(atom: landmarks.Atom) -> bool:
	"""Select the human UDG alpha carbons."""
	return atom.polymer and atom.chain == 'A' and atom.name == 'CA'


#============================================
def key(atom: landmarks.Atom) -> Site:
	"""Use author chain, residue number and atom name for the measured sites."""
	return atom.chain, atom.number, atom.name


#============================================
def point(atoms: landmarks.Atoms, site: Site) -> numpy.ndarray:
	"""Read one unique atom in author numbering."""
	return atoms.point(lambda atom: key(atom) == site)


#============================================
def is_base(atom: landmarks.Atom) -> bool:
	"""Separate the pocket base from its sugar and the rest of the strand."""
	return (atom.chain, atom.number, atom.component) == ('A', 55, 'URA') or (
		(atom.chain, atom.number, atom.component) == ('B', 5, 'P2U') and atom.name in BASE_ATOMS)


#============================================
def distance(a: numpy.ndarray, b: numpy.ndarray) -> float:
	"""Measure a Cartesian separation in Angstroms."""
	return float(numpy.linalg.norm(a - b))


#============================================
def ring_center(atoms: landmarks.Atoms) -> numpy.ndarray:
	"""Find the centroid of the six base ring atoms for camera and comparison."""
	return atoms.select(lambda atom: is_base(atom) and atom.name in RING).xyz.mean(axis=0)


#============================================
def validate(atoms: landmarks.Atoms, data: dict, code: str) -> None:
	"""Confirm the chain, assembly and ligand assumptions of the three poses."""
	if data['_pdbx_struct_assembly_gen.oper_expression'] != ['1'] or (
		data['_pdbx_struct_oper_list.type'] != ['identity operation']):
		raise ValueError(f'{code} needs the identity assembly')
	if any(atom.alt or atom.insert or atom.occupancy != 1 for atom in atoms.atoms):
		raise ValueError(f'{code} needs unambiguous unit-occupancy atom sites')
	chains = {}
	for atom in atoms.atoms:
		if atom.polymer:
			chains.setdefault(atom.chain, {})[atom.number] = atom.component
	protein = {'A': set(range(82, 305))}
	bound_dna = {'B': set(range(2, 11)), 'C': set(range(21, 31))}
	expected = protein if code == '1AKZ' else {**protein, **bound_dna}
	if {chain: set(residues) for chain, residues in chains.items()} != expected:
		raise ValueError(f'{code} polymer chains or author numbering changed')
	ligands = {atom.residue for atom in atoms.atoms if not atom.polymer and atom.component != 'HOH'}
	if code == '1EMJ':
		if chains['B'][5] != 'ASU' or ligands != {('A', 55, '', 'URA')}:
			raise ValueError('1EMJ needs the abasic B:ASU5 and detached A:URA55 products')
	elif ligands or code == '1EMH' and chains['B'][5] != 'P2U':
		raise ValueError(f'{code} ligand identities changed')
	if code != '1AKZ' and len(atoms.select(is_base).atoms) != len(BASE_ATOMS):
		raise ValueError(f'{code} needs a complete eight-atom pocket base')


#============================================
def align(atoms: landmarks.Atoms, reference: landmarks.Atoms) -> tuple[landmarks.Atoms, dict]:
	"""Register the central four-strand sheet and compare both loop conformations."""
	def ca_identity(atom: landmarks.Atom) -> tuple[str, int, str, str]:
		return atom.residue

	def anchor(atom: landmarks.Atom) -> bool:
		return any(start <= atom.number <= end for start, end in CORE)

	moving, fixed = atoms.select(is_ca).match(reference.select(is_ca), ca_identity)
	if len(moving.atoms) != 223:
		raise ValueError(f'Expected all 223 UDG C-alpha sites to match in {atoms.source.name}')
	aligned, anchor_rmsd = atoms, 0.0
	if atoms is not reference:
		fit = landmarks.fit(atoms, moving_anchors=moving.select(anchor), fixed_anchors=fixed.select(anchor))
		aligned, anchor_rmsd = fit.atoms, fit.rmsd
	moved, fixed = aligned.select(is_ca).match(fixed, ca_identity)
	metrics = {
		'core_ca_rmsd_angstrom': anchor_rmsd,
		'all_ca_rmsd_angstrom': landmarks.rmsd(moved.xyz, fixed.xyz),
		'asp145_his268_ca_angstrom': distance(point(aligned, ASP), point(aligned, HIS)),
		'loop_ca_rmsd_angstrom': {},
	}
	for start, end in LOOPS:
		def loop(atom: landmarks.Atom) -> bool:
			return start <= atom.number <= end

		metrics['loop_ca_rmsd_angstrom'][f'A:{start}-{end}'] = landmarks.rmsd(
			moved.select(loop).xyz, fixed.select(loop).xyz)
	return aligned, metrics


#============================================
def cameras(bound: landmarks.Atoms) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
	"""Face the two C-alpha markers and turn the target strand crosswise in the inset."""
	asp, his = point(bound, ASP), point(bound, HIS)
	right = asp - his
	right /= numpy.linalg.norm(right)
	up = point(bound, ('A', 204, 'CA')) - (asp + his) / 2
	up -= (up @ right) * right
	up /= numpy.linalg.norm(up)
	# This view looks into the pocket from the DNA side. The tilt clears the markers.
	eye = numpy.cross(right, up) - .30 * right - .05 * up
	closure = study.angles(tuple(eye), tuple(up))
	right = point(bound, ('B', 6, 'P')) - point(bound, ('B', 4, "O3'"))
	right /= numpy.linalg.norm(right)
	up = ring_center(bound) - point(bound, SUGAR)
	up -= (up @ right) * right
	chemistry = study.angles(tuple(numpy.cross(right, up)), tuple(up))
	return closure, chemistry


#============================================
def main_panel(atoms: landmarks.Atoms, bound: bool) -> study.Panel:
	"""Show both loops and the complete modeled DNA duplex on a thin UDG trace."""
	selected = atoms.select(lambda atom: is_ca(atom) or is_base(atom)
		or atom.polymer and atom.chain in ('B', 'C'))
	markers = [study.paint(color, 2.12, chain='A', start=number, end=number, atom_name='CA')
		for (_, number, _), color in ((ASP, ASP_COLOR), (HIS, HIS_COLOR))]
	loop_rules = [study.paint(color, 1.98, chain='A', start=start, end=end, atom_name='CA')
		for (start, end), color in zip(LOOPS, (ASP_COLOR, HIS_COLOR), strict=True)]
	dna = [study.paint(BASE, 1.14, residue_name='P2U', atom_name=name) for name in BASE_ATOMS]
	dna += [study.paint(BASE, 1.14, residue_name='URA'),
		study.paint(BACKBONE, 1.08, chain='B'), study.paint(COMPLEMENT, 1.08, chain='C')]
	asp, his = point(selected, ASP), point(selected, HIS)
	pins = (study.Pin('His268', his, (.12, .50), HIS_COLOR),
		study.Pin('Asp145', asp, (.88, .50), ASP_COLOR))
	if bound:
		pins += (study.Pin('DNA', point(selected, ('B', 9, 'P')), (.15, .82), BACKBONE),)
	focus = [*markers, *loop_rules, *dna]
	context = study.paint(PROTEIN, 1.75, chain='A', atom_name='CA')
	return study.Panel(selected, [*focus, context, OMIT], pins, (study.Span(asp, his),),
		focus=focus, wash=.48)


#============================================
def bond_rows(data: dict, prefix: str, names: tuple[str, ...]) -> zip:
	"""Read selected mmCIF columns in their deposited row order."""
	return zip(*(data[f'_{prefix}.{name}'] for name in names), strict=True)


#============================================
def chemistry_bonds(atoms: landmarks.Atoms, data: dict) -> list[tuple[Site, Site, str, float]]:
	"""Resolve component bonds and the two recorded covalent DNA flanks."""
	sites = {key(atom): atom for atom in atoms.atoms}
	residues = sorted({(atom.chain, atom.number, atom.component) for atom in atoms.atoms})
	bonds = []
	for component, a, b, order in bond_rows(data, 'chem_comp_bond', (
		'comp_id', 'atom_id_1', 'atom_id_2', 'value_order')):
		for chain, number, residue in residues:
			left, right = (chain, number, a), (chain, number, b)
			if residue == component and left in sites and right in sites:
				is_attachment = {left, right} == {SUGAR, ATTACHED}
				if is_attachment and order != 'sing':
					raise ValueError('The P2U base-sugar linkage must be a single C-C bond')
				color = BASE_BOND if is_base(sites[left]) and is_base(sites[right]) else BACKBONE_BOND
				bonds.append((left, right, color, 9.0 if is_attachment else 5.0))
	fields = ('conn_type_id', 'ptnr1_auth_asym_id', 'ptnr1_auth_seq_id', 'ptnr1_label_atom_id',
		'ptnr2_auth_asym_id', 'ptnr2_auth_seq_id', 'ptnr2_label_atom_id')
	covalent = {frozenset(((c1, int(n1), a1), (c2, int(n2), a2)))
		for kind, c1, n1, a1, c2, n2, a2 in bond_rows(data, 'struct_conn', fields) if kind == 'covale'}
	if any(frozenset(flank) not in covalent for flank in FLANKS):
		raise ValueError(f'{atoms.source.name} needs both recorded DNA flank bonds')
	if frozenset((SUGAR, DETACHED)) in covalent:
		raise ValueError('1EMJ uracil must be detached from its sugar')
	bonds.extend((left, right, BACKBONE_BOND, 6.0) for left, right in FLANKS)
	return bonds


#============================================
def chemistry_panel(atoms: landmarks.Atoms, data: dict, product: bool) -> study.Panel:
	"""Draw local measured DNA sites, with covalent connectivity behind the spheres."""
	selected = atoms.select(lambda atom: is_base(atom) or atom.chain == 'B' and (
		atom.number == 5 or atom.name in FLANK_ATOMS.get(atom.number, ())))
	bonds = chemistry_bonds(selected, data)
	if not product and not any({left, right} == {SUGAR, ATTACHED} for left, right, _, _ in bonds):
		raise ValueError('1EMH needs the deposited P2U C1-prime to C5 bond')
	segments = tuple((point(selected, left), point(selected, right), color, width)
		for left, right, color, width in bonds)

	def connectivity(project: study.Project, _size: tuple[int, int]) -> str:
		lines = []
		for left, right, color, width in segments:
			x1, y1 = project(left)
			x2, y2 = project(right)
			lines.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
				f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')
		return ''.join(lines)

	rules = [study.paint(BASE, .30, residue_name='P2U', atom_name=name) for name in BASE_ATOMS]
	rules.extend((study.paint(BASE, .30, residue_name='URA'),
		study.paint('#BB5B34', .34, residue_name='ASU', atom_name="O1'"),
		study.paint('#D3A11F', .40, residue_name='ASU', element='S'),
		study.paint(BACKBONE, .38, chain='B', element='P'),
		study.paint(BACKBONE, .30, chain='B'), OMIT))
	if product:
		pins = (study.Pin('Free uracil', point(selected, ('A', 55, 'O4')), (.25, .15), BASE),
			study.Pin('Abasic sugar', point(selected, SUGAR), (.80, .47), BACKBONE))
	else:
		attachment = (point(selected, SUGAR) + point(selected, ATTACHED)) / 2
		pins = (study.Pin('Flipped base', point(selected, ('B', 5, 'O2')), (.25, .15), BASE),
			study.Pin('C\u2013C bond', attachment, (.81, .45), BACKBONE_BOND))
	pins += (study.Pin('DNA backbone', point(selected, ('B', 6, 'P')), (.72, .84), BACKBONE),)
	return study.Panel(selected, rules, pins, backdrop=connectivity)


#============================================
def empty_pocket(atoms: landmarks.Atoms) -> study.Panel:
	"""Show apo pocket segments at the same projection and scale as the target DNA."""
	selected = atoms.select(lambda atom: is_ca(atom) and any(
		start <= atom.number <= end for start, end in ((144, 148), (268, 272))))
	rules = [study.paint(color, 1.62, chain='A', start=start, end=end)
		for (start, end), color in zip(LOOPS, (ASP_COLOR, HIS_COLOR), strict=True)]
	# Label the exposed Gln144 C-alpha beside Asp145, which projects behind the His268 loop.
	asp_loop = point(selected, ('A', 144, 'CA'))
	pins = (study.Pin('Asp145 loop', asp_loop, (.82, .06), ASP_COLOR),
		study.Pin('His268 loop', point(selected, HIS), (.16, .89), HIS_COLOR))
	return study.Panel(selected, [*rules, OMIT], pins)


#============================================
def lesson() -> study.Study:
	"""Build registered apo, trapped analog and product holds for a 15-second loop."""
	sources = tuple(landmarks.read(code) for code in DEPOSITS)
	data = tuple(inputs.read_cif(atoms.source, code)[0]
		for atoms, code in zip(sources, DEPOSITS, strict=True))
	for atoms, source, code in zip(sources, data, DEPOSITS, strict=True):
		validate(atoms, source, code)
	registered = tuple(align(atoms, sources[1]) for atoms in sources)
	(apo, apo_fit), (bound, bound_fit), (product, product_fit) = registered
	closure, chemistry = cameras(bound)
	bound_measure = bound_fit['asp145_his268_ca_angstrom']
	apo_measure = apo_fit['asp145_his268_ca_angstrom']
	states = (
		study.State('DNA-free enzyme', '1AKZ', 'The pocket is open between the two highlighted loops.',
			f'Loop span  {apo_measure:.1f} \u00c5 between the marked C\u03b1 atoms.',
			main_panel(apo, False), empty_pocket(apo)),
		study.State('Trapped substrate analog', '1EMH',
			f'The marked loop sites are {bound_measure:.1f} \u00c5 apart with the flipped base in the pocket.',
			'2\u2032-deoxypseudouridine (P2U) has a cleavage-resistant C\u2013C bond.',
			main_panel(bound, True), chemistry_panel(bound, data[1], False)),
		study.State('Cleaved analog products', '1EMJ',
			'Detached uracil stays in the pocket while the DNA backbone stays intact.',
			'4\u2032-thio-dU cleavage leaves an abasic sugar and free uracil.',
			main_panel(product, True), chemistry_panel(product, data[2], True)),
	)
	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest, 'assembly': 1,
			'deposit': f'https://www.rcsb.org/structure/{code}'}
			for atoms, code in zip(sources, DEPOSITS, strict=True)],
		'registration': {'reference': '1EMH', 'author_chain': 'A', 'anchor_ranges': CORE,
			'anchor_sites': 20, 'matched_ca_sites': 223, 'fit': 'Proper rigid Kabsch registration'},
		'metrics': {'protein': dict(zip(DEPOSITS, (apo_fit, bound_fit, product_fit), strict=True)),
			'1EMH_p2u_c1_prime_to_c5_angstrom': distance(point(bound, SUGAR), point(bound, ATTACHED)),
			'1EMJ_asu_c1_prime_to_ura_n1_angstrom': distance(point(product, SUGAR), point(product, DETACHED)),
			'1EMJ_asu_c1_prime_to_o1_prime_angstrom': distance(point(product, SUGAR), point(product, ('B', 5, "O1'"))),
			'bound_base_ring_centroid_shift_angstrom': distance(ring_center(bound), ring_center(product)),
			'flanking_links_author_sites': FLANKS,
			'flanking_link_angstrom': {code: [distance(point(atoms, left), point(atoms, right))
				for left, right in FLANKS] for code, atoms in (('1EMH', bound), ('1EMJ', product))}},
		'omissions': {'whole_view': 'Non-C-alpha protein atoms and waters. Both modeled DNA strands '
			'and detached uracil are retained in the bound poses.',
			'water_counts': {code: sum(atom.component == 'HOH' for atom in atoms.atoms)
				for code, atoms in zip(DEPOSITS, sources, strict=True)},
			'close_up': 'Apo keeps local C-alpha segments. Bound holds show B:5, short pieces of '
			'adjacent B:4 and B:6 backbone, and A:URA55 in 1EMJ. Other protein, DNA and waters are omitted. '
			'The projected strokes show covalent connectivity without specifying bond order.',
			'deposit': 'B:DT2 and C:DA21 lack 5-prime terminal P, OP1 and OP2 in both bound poses.'},
		'interpretation': 'Fixed-camera cuts compare separate crystal structures. 1EMH already has '
			'flipped P2U with a resistant C-C linkage. 1EMJ shows products of a different analog, '
			'4-prime-thio-dU. Native UDG cleaves the N1 to C1-prime bond and leaves the adjacent '
			'phosphodiester bonds intact. The poses establish neither a flip path nor reaction kinetics.',
		'references': {'pocket_closure': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1170849/',
			'analog_and_product': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC25785/',
			'native_hydrolysis': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3039872/'},
	}
	return study.Study('udg', 'Uracil-DNA glycosylase',
		'When DNA binds, do the pocket loops move closer or farther apart?',
		'Inside the pocket', closure, states, evidence, inset_angles=chemistry)


#============================================
def main() -> None:
	"""Render the complete UDG study with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
