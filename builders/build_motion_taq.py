#!/usr/bin/env python3
"""Show the fingers of Taq DNA polymerase closing over ddCTP in a fixed view."""

# PIP3 modules
import numpy

# Local modules
import protein_animator.cli
import protein_animator.morph as morph
import protein_animator.study as study
import protein_animator.landmarks as landmarks
import protein_animator.study_delivery as study_delivery


PALM_RANGES = ((604, 612), (778, 792), (819, 824))
PALM_SITES = {number for first, last in PALM_RANGES for number in range(first, last + 1)}
FINGER_SPLITS = (638, 660, 672, 700)
TEMPLATE_CHAINS = ('D', 'C')
FINGERS = '#CC5786'
O_HELIX = '#B02364'
PALM = '#176E80'
GOLD = '#FFC23F'
GOLD_INK = '#855303'
OMIT = {'selector': {}, 'omit': True}
ANGLES = study.angles((.979589, -.189195, -.067904), (-.142054, -.890583, .432068))


#============================================
def is_ca(atom: landmarks.Atom) -> bool:
	"""Select chain A protein C-alpha coordinates."""
	return atom.polymer and atom.chain == 'A' and atom.name == 'CA'


#============================================
def is_ddctp(atom: landmarks.Atom) -> bool:
	"""Select the free incoming nucleotide analog, A113 DCT."""
	return not atom.polymer and atom.residue == ('A', 113, '', 'DCT')


#============================================
def show(atom: landmarks.Atom) -> bool:
	"""Keep the protein trace, primer, template and incoming analog."""
	return is_ca(atom) or is_ddctp(atom) or (atom.polymer and atom.chain in ('B', *TEMPLATE_CHAINS))


#============================================
def atom_key(atom: landmarks.Atom) -> tuple[str, int, str, str, str]:
	"""Match author numbers and residue/atom identities with the template chain remapped."""
	chain = 'template' if atom.chain in TEMPLATE_CHAINS else atom.chain
	key = (chain, atom.number, atom.insert, atom.component, atom.name)
	return key


#============================================
def is_anchor(atom: landmarks.Atom) -> bool:
	"""Select the three palm sheet segments used in the fit."""
	return is_ca(atom) and atom.number in PALM_SITES



#============================================
def main_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Color the closing fingers, fitted palm and DNA complex in the full view."""
	template = next(atom.chain for atom in atoms.atoms if atom.chain in TEMPLATE_CHAINS)
	ddctp = study.paint(GOLD, 1.62, residue_name='DCT')
	fingers = [study.paint(O_HELIX, 2.12, chain='A', start=660, end=671, atom_name='CA'),
		study.paint(FINGERS, 2.02, chain='A', start=638, end=699, atom_name='CA')]
	palm = [study.paint(PALM, 2.03, chain='A', start=first, end=last, atom_name='CA')
		for first, last in PALM_RANGES]
	context = [study.paint('#78A8BE', 1.94, chain='A', kind='polymer', atom_name='CA'),
		study.paint('#4E9278', 1.16, chain='B', kind='polymer'),
		study.paint('#7D839E', 1.16, chain=template, kind='polymer')]
	pins = (
		study.Pin('Fingers', atoms.point(lambda atom: is_ca(atom) and atom.number == 661),
			(.22, .17), O_HELIX),
		study.Pin('Palm', atoms.point(lambda atom: is_ca(atom) and atom.number == 792),
			(.87, .28), PALM),
		study.Pin('ddCTP', atoms.point(lambda atom: is_ddctp(atom) and atom.name == 'N4'),
			(.19, .43), GOLD_INK),
	)
	focus = [ddctp, *fingers, *palm]
	panel = study.Panel(atoms, [*focus, *context, OMIT], pins=pins, focus=focus, wash=.51)
	return panel


#============================================
def inset_panel(atoms: landmarks.Atoms) -> study.Panel:
	"""Show the exact C-alpha endpoints of the palm-to-fingers distance guide."""
	subset = atoms.select(lambda atom: is_ddctp(atom) or (is_ca(atom)
		and (604 <= atom.number <= 614 or 655 <= atom.number <= 671)))
	asp = subset.point(lambda atom: atom.residue == ('A', 610, '', 'ASP'))
	arg = subset.point(lambda atom: atom.residue == ('A', 660, '', 'ARG'))
	rules = [study.paint(GOLD, 1.19, residue_name='DCT'),
		study.paint(PALM, 1.54, chain='A', start=604, end=614, atom_name='CA'),
		study.paint(O_HELIX, 1.54, chain='A', start=655, end=671, atom_name='CA'), OMIT]
	pins = (study.Pin('Asp610', asp, (.81, .88), PALM),
		study.Pin('Arg660', arg, (.17, .13), O_HELIX))
	panel = study.Panel(subset, rules, pins=pins, spans=(study.Span(asp, arg, '#2E375A'),))
	return panel


#============================================
def lesson() -> study.Study:
	"""Prepare deposited holds and an illustrative interpolation in the palm frame."""
	opened = landmarks.read('2KTQ')
	closed = landmarks.read('3KTQ')
	start, end = opened.select(show).match(closed.select(show), atom_key)
	start_ca = start.select(is_ca)
	expected_ca = set(range(295, 645)) | set(range(655, 832))
	counts = {chain: sum(atom_key(atom)[0] == chain for atom in start.atoms)
		for chain in ('B', 'template')}
	observed_ca = {atom.number for atom in start_ca.atoms}
	if observed_ca != expected_ca or len(start_ca.atoms) != len(expected_ca):
		raise ValueError('Expected the shared A295-644 and A655-831 C-alpha trace')
	if counts != {'B': 240, 'template': 267} or any(
		len(atoms.select(is_ddctp).atoms) != 27 for atoms in (start, end)):
		raise ValueError('Expected the paired primer, template and all 27 A113 DCT heavy atoms')
	anchors = start.select(is_anchor)
	fit = landmarks.fit(end, moving_anchors=end.select(is_anchor), fixed_anchors=anchors)
	end = fit.atoms
	end_ca = end.select(is_ca)
	first_helix, second_helix = (atoms.select(lambda atom: 660 <= atom.number <= 671)
		for atoms in (start_ca, end_ca))
	ca_rows = [index for index, atom in enumerate(start.atoms) if is_ca(atom)]
	splits = tuple(('A', residue) for residue in FINGER_SPLITS)
	path = morph.Path(start_ca.xyz, end_ca.xyz, tuple(atom.residue for atom in start_ca.atoms), splits)
	insets = tuple(inset_panel(atoms) for atoms in (start, end))
	gaps = [float(numpy.linalg.norm(panel.spans[0].a - panel.spans[0].b)) for panel in insets]
	ligands = [atoms.select(is_ddctp) for atoms in (start, end)]
	occupancies = [sorted({atom.occupancy for atom in atoms.atoms}) for atoms in ligands]
	if any(len(values) != 1 for values in occupancies):
		raise ValueError('Each DCT coordinate set needs a consistent deposited occupancy')

	metadata = (
		('Open complex', '2KTQ', 'The open fingers leave a wide gap beside the incoming ddCTP.'),
		('Closed fingers', '3KTQ', 'The fingers close around ddCTP, already present in both structures.'),
	)
	states = tuple(study.State(name, f'{source} \u00b7 ddCTP {occupancy[0]:.0%} occupancy', caption,
		f'C\u03b1 gap  {gap:.2f} \u00c5', main_panel(atoms), inset)
		for (name, source, caption), occupancy, gap, atoms, inset in zip(
			metadata, occupancies, gaps, (start, end), insets, strict=True))

	def interpolate(progress: float) -> study.State:
		"""Use the relaxed trace and blend shared DNA and ddCTP coordinates."""
		if progress == 0:
			return states[0]
		if progress == 1:
			return states[1]
		coordinates = (1 - progress) * start.xyz + progress * end.xyz
		coordinates[ca_rows] = path.coordinates(progress)
		atoms = start.moved(coordinates)
		state = study.State('Illustrated fingers closure', 'Endpoint interpolation',
			'Follow the pink fingers over the gold ddCTP in this illustrated motion.',
			'Guide follows interpolated positions.', main_panel(atoms), inset_panel(atoms))
		return state

	evidence = {
		'inputs': [{'source': atoms.source.name, 'sha256': atoms.digest,
			'deposit': f'https://www.rcsb.org/structure/{atoms.source.stem}'} for atoms in (opened, closed)],
		'reference': 'Li, Korolev and Waksman (1998), https://doi.org/10.1093/emboj/17.24.7514',
		'selection': 'Klentaq1 ternary complexes, monomeric assembly 1 matches each asymmetric unit. '
			'Author A protein C-alpha, primer B101-112 including incorporated ddCMP, '
			'template D204-216 (open) to C204-216 (closed), and all 27 incoming A113 DCT atoms. '
			'Match residue types and atom names using author numbering.',
		'omissions': 'All non-C-alpha protein atoms, closed-only A293-294 and A645-654, open-only '
			'A832, closed-only template A203 and G204 phosphate atoms P, OP1, OP2, Mg and waters.',
		'fit': {'method': 'Proper Kabsch, closed to open', 'palm_ca_ranges': PALM_RANGES,
			'anchor_sites': len(anchors.atoms), 'anchor_rmsd_angstrom': fit.rmsd,
			'rotation_row_vector': fit.rotation.tolist(), 'translation_angstrom': fit.translation.tolist()},
		'metrics': {'matched_ca': len(start_ca.atoms), 'matched_dna_atoms': counts,
			'D610_to_R660_ca_gap_angstrom': gaps, 'DCT_occupancy': [values[0] for values in occupancies],
			'O_helix_ca_rmsd_angstrom': landmarks.rmsd(first_helix.xyz, second_helix.xyz),
			'DCT_fit_rmsd_angstrom': landmarks.rmsd(ligands[0].xyz, ligands[1].xyz)},
		'interpretation': 'Incoming ddCTP is present in both holds. Its low open-state occupancy '
			'and patchy triphosphate density limit endpoint comparisons. The fingers approach the palm '
			'over the analog. The inset measures three-dimensional C-alpha separation; the line is '
			'its projection. A focus exposure fades context. The interlude relaxes a split C-alpha '
			'path and linearly blends DNA and DCT. It illustrates the two endpoints without implying '
			'a molecular trajectory, timing or a chemical reaction.',
	}
	result = study.Study('taq', 'Taq polymerase and ddCTP',
		'Which part of Taq moves to enclose the gold nucleotide?', 'The nucleotide cleft',
		ANGLES, states, evidence, interpolate=interpolate)
	return result


#============================================
def main() -> None:
	"""Render the complete Taq study through the native pipeline."""
	study_delivery.render(protein_animator.cli.renderer(__doc__), lesson())


if __name__ == '__main__':
	main()
