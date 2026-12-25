#!/usr/bin/env python3
"""Compare a peeling DNA end and its histone contact in three deposited nucleosomes."""

# PIP3 modules
import numpy
import scipy.spatial.distance

# Local modules
import protein_animator.cli
import protein_animator.study as study
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


DEPOSITS = ('6ESF', '6ESH', '6ESI')
CLASSES = (1, 3, 4)
ANCHOR_RANGES = {'B': (25, 101), 'G': (16, 117), 'H': (33, 121)}
HISTONES = 'ABCDEFGH'
DNA_CHAINS = 'IJ'
PEEL_PAIR = -63
H2A = '#ED8657'
H2B = '#D49D42'
L1 = '#F2B631'
DNA = {'I': '#399CCF', 'J': '#526ABB'}
CONTEXT = {'A': '#508B8C', 'B': '#6EADB0', 'E': '#508B8C', 'F': '#6EADB0',
	'G': '#598C9C', 'H': '#83A7AD'}
MAIN_EYE = (0.9866147399, -0.0375831164, -0.1586784935)
MAIN_UP = (0.1289951036, -0.4154083659, 0.9004421985)
DNA_INK = '#244A8C'
HISTONE_INK = '#79500D'


#============================================
def marker(atoms: landmarks.Atoms, chain: str, number: int, name: str) -> numpy.ndarray:
	"""Return the coordinate of one measured atom in author numbering."""
	point = atoms.point(lambda atom: atom.chain == chain and atom.number == number and atom.name == name)
	return point


#============================================
def sugar(atom: landmarks.Atom) -> bool:
	"""Select the measured C1-prime positions that mark paired nucleotides."""
	return atom.chain in DNA_CHAINS and atom.name == "C1'"


#============================================
def pair_centers(atoms: landmarks.Atoms) -> dict[int, numpy.ndarray]:
	"""Pair the two antiparallel strands and verify the modeled complement."""
	strands = [{atom.number: (atom.component, xyz) for atom, xyz in zip(atoms.atoms, atoms.xyz, strict=True)
		if atom.chain == chain and sugar(atom)} for chain in DNA_CHAINS]
	first, second = strands
	complement = {'DA': 'DT', 'DC': 'DG', 'DG': 'DC', 'DT': 'DA'}
	if set(first) != {-number for number in second} or any(
		complement[base] != second[-number][0] for number, (base, _) in first.items()
	):
		raise ValueError(f'Unexpected modeled DNA register in {atoms.source.name}')
	result = {number: (xyz + second[-number][1]) / 2 for number, (_, xyz) in first.items()}
	return result


#============================================
def anchors(atoms: landmarks.Atoms) -> landmarks.Atoms:
	"""Select the wrapped-side H4 and H2A-H2B reference backbone."""
	result = atoms.select(lambda atom: atom.name == 'CA' and atom.chain in ANCHOR_RANGES
		and ANCHOR_RANGES[atom.chain][0] <= atom.number <= ANCHOR_RANGES[atom.chain][1])
	if len(result.atoms) != 268:
		raise ValueError(f'Expected 268 wrapped-side reference sites in {atoms.source.name}')
	return result


#============================================
def l1(atom: landmarks.Atom) -> bool:
	"""Select the DNA-facing H2B loop in the peeling-side dimer."""
	return atom.chain == 'D' and 47 <= atom.number <= 51


#============================================
def is_inset(atom: landmarks.Atom) -> bool:
	"""Keep the same local histone segments and base pairs in all three poses."""
	if atom.chain in DNA_CHAINS:
		pair = atom.number if atom.chain == 'I' else -atom.number
		return -59 <= pair <= -52
	return (atom.chain == 'C' and 67 <= atom.number <= 86
		or atom.chain == 'D' and 34 <= atom.number <= 68)


#============================================
def main_panel(atoms: landmarks.Atoms, centers: dict[int, numpy.ndarray]) -> study.Panel:
	"""Keep the complete histone octamer and both strands in the fixed wide view."""
	dimer = [study.paint(L1, 1.30, chain='D', start=47, end=51),
		study.paint(H2A, 1.26, chain='C'), study.paint(H2B, 1.26, chain='D')]
	strands = [study.paint(color, 1.15, chain=chain) for chain, color in DNA.items()]
	context = [study.paint(color, 1.26, chain=chain) for chain, color in CONTEXT.items()]
	if PEEL_PAIR in centers:
		peel_pin = study.Pin(f'Pair \u2212{-PEEL_PAIR}', centers[PEEL_PAIR], (.84, .87), DNA_INK)
	else:
		last_pair = min(centers)
		peel_pin = study.Pin(f'Last modeled pair \u2212{-last_pair}', centers[last_pair], (.80, .91), DNA_INK)
	wrapped_end = marker(atoms, 'I', 73, "C1'")
	active_dimer = marker(atoms, 'D', 45, 'CA')
	pins = (
		peel_pin,
		study.Pin('Wrapped end', wrapped_end, (.17, .81), DNA_INK),
		study.Pin('H2A\u2013H2B', active_dimer, (.83, .23), HISTONE_INK),
	)
	peel_strands = [study.paint(DNA['I'], 1.15, chain='I', start=-73, end=-48),
		study.paint(DNA['J'], 1.15, chain='J', start=48, end=73)]
	return study.Panel(atoms, [*dimer, *strands, *context], pins=pins,
		focus=[*dimer, *peel_strands], wash=.47)


#============================================
def inset_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Magnify the same local H2B loop and modeled duplex window in every pose."""
	loop = study.paint(L1, 1.28, chain='D', start=47, end=51)
	strands = [study.paint(color, 1.10, chain=chain) for chain, color in DNA.items()]
	histones = [study.paint(H2A, 1.08, chain='C'), study.paint(H2B, 1.08, chain='D')]
	pins = (
		study.Pin('H2B loop L1', marker(atoms, 'D', 49, 'CA'), (.16, .04), HISTONE_INK),
		study.Pin('DNA duplex', marker(atoms, 'J', 55, "C1'"), (.43, .93), DNA_INK),
	)
	return study.Panel(atoms, [loop, *strands, *histones], pins=pins,
		focus=[loop, *strands], wash=.30)


#============================================
def local_markers(atoms: landmarks.Atoms) -> tuple[numpy.ndarray, numpy.ndarray]:
	"""Return loop C-alpha positions and the same nearby C1-prime sites in each pose."""
	loop = atoms.select(lambda atom: l1(atom) and atom.name == 'CA').xyz
	duplex = atoms.select(lambda atom: sugar(atom) and is_inset(atom) and abs(atom.number) <= 58).xyz
	if len(loop) != 5 or len(duplex) != 14:
		raise ValueError(f'Incomplete local loop or duplex landmarks in {atoms.source.name}')
	return loop, duplex


#============================================
def inset_angles(local: tuple[tuple[numpy.ndarray, numpy.ndarray], ...]) -> tuple[float, float, float]:
	"""Put the class 3 DNA direction and the class 3-to-4 loop shift in the image plane."""
	loop, duplex = local[1]
	toward_dna = duplex.mean(axis=0) - loop.mean(axis=0)
	shift = local[2][0].mean(axis=0) - loop.mean(axis=0)
	eye = numpy.cross(toward_dna, shift)
	up = numpy.cross(eye, toward_dna)
	return study.angles(tuple(eye), tuple(up))


#============================================
def evidence_for(poses: tuple[landmarks.Atoms, ...], pairs: tuple[dict[int, numpy.ndarray], ...],
	local: tuple[tuple[numpy.ndarray, numpy.ndarray], ...], anchor_rmsds: list[float]) -> dict:
	"""Record preserved input identities, geometry, coverage and display selections."""
	loop_before = local[1][0].mean(axis=0)
	loop_shift = local[2][0].mean(axis=0) - loop_before
	toward_dna = local[1][1].mean(axis=0) - loop_before
	dimer_before, dimer_after = (pose.select(lambda a: a.chain in ('C', 'D') and a.name == 'CA')
		for pose in poses[1:])
	dimer_before, dimer_after = dimer_before.match(dimer_after, lambda atom: atom.residue)
	dimer_shift = dimer_after.xyz.mean(axis=0) - dimer_before.xyz.mean(axis=0)
	metrics = {
		'pair_minus63_shift_1_to_3_angstrom': float(numpy.linalg.norm(pairs[1][PEEL_PAIR] - pairs[0][PEEL_PAIR])),
		'pair_plus73_shift_1_to_3_angstrom': float(numpy.linalg.norm(pairs[1][73] - pairs[0][73])),
		'pair_minus63_present': [PEEL_PAIR in centers for centers in pairs],
		'loop_centroid_shift_3_to_4_angstrom': float(numpy.linalg.norm(loop_shift)),
		'loop_shift_toward_class3_duplex_angstrom': float(loop_shift @ toward_dna / numpy.linalg.norm(toward_dna)),
		'common_dimer_ca_centroid_shift_3_to_4_angstrom': float(numpy.linalg.norm(dimer_shift)),
		'loop_ca_to_dna_c1prime_min_angstrom': [float(scipy.spatial.distance.cdist(loop, dna).min())
			for loop, dna in local],
	}
	result = {
		'inputs': [{'source': pose.source.name, 'sha256': pose.digest, 'class': class_number,
			'deposit': f'https://www.rcsb.org/structure/{pose.source.stem}',
			'map_resolution_angstrom': resolution, 'modeled_atoms': len(pose.atoms),
			'paired_base_count': len(centers), 'dna_pair_range': [min(centers), max(centers)],
			'histone_residue_count_by_author_chain': {chain: len({a.number for a in pose.atoms if a.chain == chain})
				for chain in HISTONES}}
			for pose, class_number, resolution, centers in zip(poses, CLASSES, (3.7, 5.1, 6.3), pairs, strict=True)],
		'primary_study': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5800490/',
		'assembly': 'One recombinant Xenopus histone octamer and both Widom 601 strands. '
			'Assembly 1 is the identity copy of all ten deposited chains.',
		'registration': {'fixed_class': 1, 'fit': 'Proper rigid Kabsch, determinant +1',
			'anchor_sites': 268, 'author_ca_ranges': ANCHOR_RANGES, 'rmsd_angstrom': anchor_rmsds},
		'selections': {
			'whole': 'All modeled heavy atoms in author chains A through J in each deposit.',
			'histone_focus': 'Peeling-side H2A chain C and H2B chain D, including H2B L1 D47 through D51.',
			'close_up': 'C67 through C86, D34 through D68 and DNA pairs -59 through -52.',
			'dna_register': "Pair n is I n and J -n. Centers are midpoints of measured C1' sites.",
			'wide_dna_pin_by_class': [PEEL_PAIR if PEEL_PAIR in centers else min(centers) for centers in pairs],
			'local_measurement': "H2B D47 through D51 C-alpha against C1' sites of pairs -58 through -52.",
			'cameras': 'Wide view projects the class 3 DNA lift to the right. The close-up puts '
				'the local loop shift and its direction toward DNA in the image plane.',
		},
		'omissions': 'The main view preserves each deposited coverage. Undeposited DNA ends, histone '
			'tails and side-chain sites remain absent. The close-up omits atoms outside its fixed window.',
		'interpretation': 'Three registered cryo-EM classes are shown as cuts in teaching order. '
			'The local H2B shift differs from rigid translation of the dimer. The shorter class 4 tip '
			'reflects weak density and incomplete model coverage. The poses do not establish kinetics '
			'or a transition pathway.',
		'metrics': metrics,
	}
	return result


#============================================
def lesson() -> study.Study:
	"""Build the measured class 1, 3 and 4 structural comparison."""
	deposits = tuple(landmarks.read(code) for code in DEPOSITS)
	if any({atom.chain for atom in pose.atoms} != set(HISTONES + DNA_CHAINS) or any(
		atom.chain != atom.label or not atom.polymer or atom.alt or atom.insert
		for atom in pose.atoms) for pose in deposits):
		raise ValueError('Expected ten matching author and label polymer chains with single atom sites')
	fixed = anchors(deposits[0])
	aligned = [deposits[0]]
	anchor_rmsds = [0.0]
	for pose in deposits[1:]:
		matched_fixed, moving = fixed.match(anchors(pose), lambda atom: atom.residue)
		if len(matched_fixed.atoms) != len(fixed.atoms):
			raise ValueError(f'Wrapped-side reference residue identities changed in {pose.source.name}')
		fit = landmarks.fit(pose, moving_anchors=moving, fixed_anchors=matched_fixed)
		aligned.append(fit.atoms)
		anchor_rmsds.append(fit.rmsd)
	poses = tuple(aligned)
	pairs = tuple(pair_centers(pose) for pose in poses)
	if tuple(min(centers) for centers in pairs) != (-73, -63, -59):
		raise ValueError('Modeled DNA tip coverage differs from the three described classes')
	local = tuple(local_markers(pose) for pose in poses)
	evidence = evidence_for(poses, pairs, local, anchor_rmsds)
	peel = evidence['metrics']['pair_minus63_shift_1_to_3_angstrom']
	shift = evidence['metrics']['loop_centroid_shift_3_to_4_angstrom']
	copy = (
		('DNA wrapped', 'DNA winds around the histone core, with both ends modeled.',
			'Follow the gold H2B loop beside the blue duplex.'),
		('One DNA end lifts', f'Pair \u2212{-PEEL_PAIR} shifts about {peel:.0f} \u00c5 as the other end stays wrapped.',
			'The DNA lifts away from the neighboring H2B loop.'),
		('Loop closer to DNA', f'The flexible DNA tip, including pair \u2212{-PEEL_PAIR}, is unresolved in this model.',
			f'The H2B loop shifts about {shift:.0f} \u00c5 toward DNA relative to class 3.'),
	)
	states = tuple(study.State(name, f'{pose.source.stem} \u00b7 Class {class_number}', caption, detail,
		main_panel(pose, centers), inset_panel(pose.select(is_inset)))
		for pose, class_number, centers, (name, caption, detail) in zip(poses, CLASSES, pairs, copy, strict=True))
	result = study.Study('nucleosome', 'A nucleosome loosens its grip',
		'When one DNA end peels away, will the nearby histone loop follow it?',
		'At the peeling-side dimer', study.angles(MAIN_EYE, MAIN_UP), states, evidence,
		inset_angles=inset_angles(local))
	return result


#============================================
def main() -> None:
	"""Build the complete nucleosome study with the native renderer."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
