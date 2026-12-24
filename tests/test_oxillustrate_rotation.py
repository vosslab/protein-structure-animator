"""Protect fixed molecular origin, rigid rotation and full-turn clipping safety."""

import numpy

import protein_animator.native as native
import protein_animator.views as views


def test_fixed_origin_and_sphere_bounds_cover_full_turn() -> None:
	coordinates = numpy.array([[18., -12., 4.], [28., 9., -8.], [22., 3., 15.]])
	framing = native.fixed_framing(coordinates)
	origin, scale, depth = framing
	for pose in views.orbit([15, 25, 0], [], 125):
		center = native.fixed_pose(pose.angles, framing)['center']
		points = numpy.array([native.rotated(point, pose.angles) - center
			for point in coordinates])
		assert numpy.allclose(native.rotated(origin, pose.angles) - center, [0, 0, -depth])
		assert numpy.allclose(numpy.linalg.norm(points[1] - points[0]),
			numpy.linalg.norm(coordinates[1] - coordinates[0]))
		assert ((numpy.abs(points[:, :2]) + 1.8) * scale <= 290).all()
		assert (points[:, 2] + 1.8 < 0).all()
	assert numpy.allclose(native.rotated(numpy.array([1., 0., 0.]), [0, 0, 90]), [0, 1, 0])
