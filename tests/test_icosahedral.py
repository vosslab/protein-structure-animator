"""Verify the symmetry sightlines and native playback poses."""

import numpy
import scipy.spatial.transform

import protein_animator.icosahedral
import protein_animator.native


def test_symmetry_views_find_incident_axes_in_file_coordinates() -> None:
	rotations = scipy.spatial.transform.Rotation
	group = rotations.create_group('I').as_matrix()
	frame = rotations.from_rotvec([1.2, 0.7, -0.3]).as_matrix()
	file_group = frame @ group @ frame.T
	# Model the small loss of orthogonality from a rounded deposition frame.
	rounded = numpy.diag([1.0005, 0.9998, 1.0001])
	views = protein_animator.icosahedral.symmetry_views(
		rounded @ file_group @ numpy.linalg.inv(rounded))
	assert set(views) == {5, 2, 3}
	for fold, view in views.items():
		numpy.testing.assert_allclose(view @ view.T, numpy.eye(3), atol=1e-12)
		numpy.testing.assert_allclose(numpy.linalg.det(view), 1, atol=1e-12)
		axis = view[2]
		fixed = numpy.linalg.norm(file_group @ axis - axis, axis=1) < 1e-6
		assert numpy.count_nonzero(fixed) == fold
	cosines = [views[start][2] @ views[stop][2] for start, stop in ((5, 2), (2, 3), (3, 5))]
	separation = numpy.degrees(numpy.arccos(cosines))
	numpy.testing.assert_allclose(separation, [31.717474, 20.905157, 37.377368],
		atol=1e-4, rtol=0)


#============================================
def test_tour_holds_views_and_eases_through_the_loop_seam() -> None:
	rotations = scipy.spatial.transform.Rotation
	group = rotations.create_group('I').as_matrix()
	views = protein_animator.icosahedral.symmetry_views(group)
	hold, turns = 3, (5, 9, 7)
	frames = protein_animator.icosahedral.tour(group, hold, turns)
	assert len(frames) == 3 * hold + sum(turns)
	matrices = [numpy.column_stack([protein_animator.native.rotated(axis, orientation)
		for axis in numpy.eye(3)]) for orientation, _ in frames]
	start = 0
	for fold, count in zip((5, 2, 3), turns, strict=True):
		stop = start + hold + count
		assert [label for _, label in frames[start:stop]] == [fold] * hold + [None] * count
		for view in matrices[start:start + hold]:
			numpy.testing.assert_allclose(view, views[fold], atol=1e-12)
		leg = numpy.array(matrices[start + hold - 1:stop] + [matrices[stop % len(matrices)]])
		relative = leg[1:] @ leg[:-1].transpose(0, 2, 1)
		steps = rotations.from_matrix(relative).magnitude()
		assert 0 < steps[0] < steps[count // 2]
		assert 0 < steps[-1] < steps[count // 2]
		start = stop
