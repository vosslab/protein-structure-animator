"""Protect geometric contracts for native protein motion."""

import pathlib
from unittest import mock

import numpy
import pytest
import scipy.spatial.transform

import protein_animator.landmarks as landmarks
import protein_animator.morph as morph
import protein_animator.motion as motion
import protein_animator.motion_sites as motion_sites


def _sites(keys: tuple[tuple[str, int, str, str], ...], coordinates: numpy.ndarray,
	label_seq_ids: tuple[str, ...] | None = None) -> motion_sites.Sites:
	"""Build an in-memory CA site set for geometry-only contracts."""
	if label_seq_ids is None:
		label_seq_ids = tuple(str(index) for index in range(1, len(keys) + 1))
	return motion_sites.Sites(keys, numpy.asarray(coordinates, dtype=float), {
		'_atom_site.label_seq_id': label_seq_ids,
		'_atom_site.label_comp_id': tuple(key[3] for key in keys),
	})


def test_prepare_registers_nonsymmetric_endpoints_with_proper_handedness() -> None:
	"""Registration retains matched identities, omissions, and molecular handedness."""
	keys = (
		('A', 1, '', 'GLY'), ('A', 2, '', 'ALA'), ('A', 3, '', 'SER'),
		('A', 4, '', 'THR'), ('A', 5, '', 'VAL'),
	)
	reference_coordinates = numpy.array([
		[1.0, -2.0, 3.0], [4.0, 0.5, -1.0], [-3.0, 2.0, 0.0],
		[2.0, 5.0, 4.0], [-1.0, -4.0, 2.0],
	])
	rotation = scipy.spatial.transform.Rotation.from_euler(
		'xyz', (31.0, -17.0, 52.0), degrees=True).as_matrix()
	translation = numpy.array([7.0, -5.0, 11.0])
	start_keys = (
		('A', 101, '', 'GLY'), ('A', 102, '', 'ALA'), ('A', 103, '', 'SER'),
		('A', 105, '', 'VAL'), ('A', 106, '', 'LEU'),
	)
	start_coordinates = numpy.vstack((
		(reference_coordinates[[0, 1, 2, 4]] - translation) @ rotation.T,
		numpy.array([[12.0, -8.0, 6.0]]),
	))
	by_name = {
		'reference.cif': _sites(keys, reference_coordinates),
		'start.cif': _sites(start_keys, start_coordinates, ('1', '2', '3', '5', '6')),
	}
	with mock.patch.object(motion_sites, 'read', side_effect=lambda source, chains: by_name[source.name]):
		prepared = motion.prepare(
			pathlib.Path('reference.cif'), ('A',), motion.Pair('start', (('A', 1, 3),)),
			pathlib.Path('start.cif'))

	assert numpy.allclose(prepared.record['rotation'], rotation, rtol=0, atol=1e-12)
	assert numpy.allclose(prepared.record['translation'], translation, rtol=0, atol=1e-12)
	assert numpy.isclose(prepared.record['determinant'], 1.0, rtol=0, atol=1e-12)
	assert prepared.record['omissions'] == {
		'reference_only': [{'auth_chain': 'A', 'auth_seq_id': 4, 'ins': '', 'comp': 'THR'}],
		'start_only': [{'auth_chain': 'A', 'auth_seq_id': 106, 'ins': '', 'comp': 'LEU'}],
	}
	assert prepared.sites.keys == (keys[0], keys[1], keys[2], keys[4])
	assert 'label sequence ID' in prepared.record['identity_convention']
	assert numpy.allclose(prepared.coordinates(0), prepared.coordinates(1), rtol=0, atol=1e-12)


def test_landmark_fit_uses_paired_anchors_for_alignment_and_rmsd() -> None:
	"""A source row reorder preserves the fit evidence and the ligand's alignment."""
	anchors = tuple(landmarks.Atom(
		chain='A', label='A', number=row + 1, insert='', component='GLY', name='CA', element='C',
		alt='', occupancy=1.0, position=row + 1, polymer=True, id=str(row + 1), row=row,
	) for row in range(4))
	ligand = landmarks.Atom(
		chain='A', label='B', number=5, insert='', component='ATP', name='PA', element='P',
		alt='', occupancy=1.0, position=None, polymer=False, id='5', row=4,
	)
	moving_xyz = numpy.array([[-2, 0, 0], [2, 0, 0], [0, -3, 0], [0, 3, 0], [1, 2, 4]])
	rotation = numpy.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
	translation = numpy.array([7, -5, 11])
	# Stretch the x-axis pair by one Angstrom per site without changing the fit's center or axes.
	fixed_xyz = (moving_xyz[:4] * [1.5, 1, 1]) @ rotation + translation
	mobile = landmarks.Atoms(pathlib.Path('mobile.cif'), 'mobile', (*anchors, ligand), moving_xyz, {}, ())
	reference = landmarks.Atoms(pathlib.Path('reference.cif'), 'reference', anchors, fixed_xyz, {}, ())
	fixed, moving = reference.take((2, 0, 3, 1)).match(mobile, lambda atom: atom.residue)

	fit = landmarks.fit(mobile, moving_anchors=moving, fixed_anchors=fixed)

	numpy.testing.assert_allclose(fit.rotation, rotation, rtol=0, atol=1e-12)
	numpy.testing.assert_allclose(fit.translation, translation)
	numpy.testing.assert_allclose(fit.atoms.point(lambda atom: atom == ligand), [9, -6, 15])
	assert fit.rmsd == pytest.approx(numpy.sqrt(2 / 4))


def test_path_preserves_exact_endpoints_and_does_not_span_a_missing_site() -> None:
	"""A sequence gap remains unlinked while exact requested endpoints remain available."""
	start = numpy.array([[0.0, 0.0, 0.0], [100.0, 0.0, 0.0]])
	end = numpy.array([[0.0, 0.0, 0.0], [200.0, 0.0, 0.0]])
	path = morph.Path(start, end, (('A', 1, '', 'GLY'), ('A', 3, '', 'SER')))

	assert numpy.array_equal(path.coordinates(0), start)
	assert numpy.array_equal(path.coordinates(1), end)
	assert numpy.array_equal(path.coordinates(.5), (start + end) / 2)


def test_path_uses_rigid_intermediate_geometry_instead_of_straight_coordinates() -> None:
	"""A rotating domain keeps its within-domain CA distances at the midpoint."""
	start = numpy.array([[0.0, 0.0, 0.0], [4.0, 0.0, 0.0], [0.0, 3.0, 0.0]])
	rotation = numpy.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
	end = start @ rotation + numpy.array([8.0, -3.0, 2.0])
	path = morph.Path(start, end, (
		('A', 1, '', 'GLY'), ('A', 2, '', 'ALA'), ('A', 3, '', 'SER')))
	middle = path.coordinates(.5)
	straight_middle = (start + end) / 2

	assert numpy.isclose(numpy.linalg.norm(middle[0] - middle[1]), 4.0, atol=1e-6)
	assert numpy.linalg.norm(straight_middle[0] - straight_middle[1]) < 3.0


def test_hinge_motion_is_reversible_and_rigid_within_each_half() -> None:
	"""Counter-rotated halves preserve their own geometry and reverse cleanly."""
	keys = (
		('A', 1, '', 'GLY'), ('A', 2, '', 'ALA'),
		('B', 1, '', 'SER'), ('B', 2, '', 'THR'),
	)
	start = numpy.array([
		[-3.0, 0.0, 1.0], [-1.0, 2.0, 4.0],
		[3.0, -2.0, 0.0], [5.0, 1.0, 3.0],
	])
	hinge = motion.Hinge('B', (1.0, -2.0, 0.5), (1.0, 2.0, -1.0), -73.0, 73.0)
	prepared = motion.Prepared(_sites(keys, start), {}, hinge=hinge)
	middle = prepared.coordinates(.5)
	end = prepared.coordinates(1)
	reverse = motion.Prepared(_sites(keys, end), {}, hinge=motion.Hinge(
		'B', hinge.pivot, hinge.axis, 73.0, -73.0)).coordinates(1)

	assert numpy.array_equal(prepared.coordinates(0), start)
	assert numpy.allclose(reverse, start, rtol=0, atol=1e-12)
	assert numpy.allclose(
		[numpy.linalg.norm(middle[0] - middle[1]), numpy.linalg.norm(middle[2] - middle[3])],
		[numpy.linalg.norm(start[0] - start[1]), numpy.linalg.norm(start[2] - start[3])],
		rtol=0, atol=1e-12)


def test_hinge_can_open_one_author_range_while_leaving_remaining_sites_bit_identical() -> None:
	"""A cap hinge moves only its inclusive author-residue interval when requested."""
	keys = (
		('A', 214, '', 'GLY'), ('A', 215, '', 'ALA'), ('A', 433, '', 'SER'),
		('A', 434, '', 'THR'), ('A', 723, '', 'PTR'),
	)
	start = numpy.array([
		[-4.0, 0.0, 2.0], [-2.0, 3.0, 1.0], [1.0, -1.0, 4.0],
		[3.0, 2.0, -2.0], [6.0, -3.0, 5.0],
	])
	hinge = motion.Hinge('A', (1.0, -2.0, .5), (1.0, 2.0, -1.0), 37.0, 0.0,
		(215, 433))
	prepared = motion.Prepared(_sites(keys, start), {}, hinge=hinge)
	end = prepared.coordinates(1)

	assert numpy.array_equal(prepared.coordinates(0), start)
	assert numpy.array_equal(end[[0, 3, 4]], start[[0, 3, 4]])
	assert not numpy.array_equal(end[[1, 2]], start[[1, 2]])


def test_prepare_hinge_records_selected_range_and_rejects_empty_half() -> None:
	"""Hinge provenance names selected and remaining transformations explicitly."""
	keys = (
		('A', 214, '', 'GLY'), ('A', 215, '', 'ALA'), ('A', 433, '', 'SER'),
		('A', 434, '', 'THR'),
	)
	sites = _sites(keys, numpy.array([
		[-4.0, 0.0, 2.0], [-2.0, 3.0, 1.0], [1.0, -1.0, 4.0], [3.0, 2.0, -2.0],
	]))
	hinge = motion.Hinge('A', (1.0, -2.0, .5), (1.0, 2.0, -1.0), 37.0, 0.0,
		(215, 433))
	with mock.patch.object(motion_sites, 'read', return_value=sites):
		prepared = motion.prepare(pathlib.Path('reference.cif'), ('A',), hinge, None)

	assert prepared.record['hinge']['selected_chains'] == 'A'
	assert prepared.record['hinge']['residue_range'] == [215, 433]
	assert set(prepared.record['actual_rotation']) == {'selected', 'remaining'}
	assert set(prepared.record['translation']) == {'selected', 'remaining'}
	assert set(prepared.record['determinant']) == {'selected', 'remaining'}
	with mock.patch.object(motion_sites, 'read', return_value=sites):
		with pytest.raises(ValueError, match='selected and remaining'):
			motion.prepare(pathlib.Path('reference.cif'), ('A',), motion.Hinge(
				'A', (1.0, -2.0, .5), (1.0, 2.0, -1.0), 37.0, 0.0, (214, 434)), None)


def test_prepare_pair_rejects_a_requested_chain_without_matched_sites() -> None:
	"""A deposited requested chain must retain at least one matched CA identity."""
	reference = _sites((
		('A', 1, '', 'GLY'), ('A', 2, '', 'ALA'), ('A', 3, '', 'SER'),
		('B', 1, '', 'THR'),
	), numpy.array([
		[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [2.0, 2.0, 2.0],
	]))
	start = _sites(reference.keys[:3], reference.xyz[:3])
	by_name = {'reference.cif': reference, 'start.cif': start}
	with mock.patch.object(motion_sites, 'read', side_effect=lambda source, chains: by_name[source.name]):
		with pytest.raises(ValueError, match=r"\('B',\)"):
			motion.prepare(pathlib.Path('reference.cif'), ('A', 'B'),
				motion.Pair('start', (('A', 1, 3),)), pathlib.Path('start.cif'))


def test_prepare_hinge_rejects_nonfinite_or_zero_axis() -> None:
	"""An authored hinge requires a finite axis with a meaningful direction."""
	sites = _sites((('A', 1, '', 'GLY'), ('B', 1, '', 'ALA')),
		numpy.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0]]))
	for axis in ((0.0, 0.0, 0.0), (numpy.nan, 1.0, 0.0)):
		with mock.patch.object(motion_sites, 'read', return_value=sites):
			with pytest.raises(ValueError, match='finite and nonzero'):
				motion.prepare(pathlib.Path('reference.cif'), ('A', 'B'),
					motion.Hinge('A', (0.0, 0.0, 0.0), axis, 1.0, 0.0), None)
