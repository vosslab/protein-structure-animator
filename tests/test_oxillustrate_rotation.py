"""Protect fixed molecular origin, rigid rotation and full-turn clipping safety."""

import pathlib
import unittest.mock

import numpy
import pytest

import protein_animator.native as native
import protein_animator.views as views
import protein_animator.structures as structures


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


#============================================
def test_gallery_framing_includes_large_spheres_in_later_reveal(tmp_path: pathlib.Path) -> None:
	coordinates = numpy.array([[0., 0., 0.], [10., 0., 0.]])
	source = tmp_path / 'example.cif'
	source.write_text('data_example\n')
	structure = structures.Structure(source, tmp_path, coordinates, {}, source, native.sha256(source))
	radius = 8.0
	poses = [views.View([0, 0, 0], [views.paint(views.BLUE)]),
		views.View([0, 90, 0], [views.paint(views.BLUE)], ([views.paint(views.GOLD, radius=radius)], .5))]
	with unittest.mock.patch.object(views, 'render_framed_views') as render:
		views.render_views(tmp_path / 'illustrate', structure, poses, fps=30)
	render.assert_called_once()
	origin, scale, depth = render.call_args.args[-1]
	reach = numpy.linalg.norm(coordinates - origin, axis=1).max() + radius
	assert reach * scale <= native.CANVAS_SIZE / 2 - native.FRAMING_MARGIN
	assert reach < depth


#============================================
def test_changed_prepared_source_preserves_completed_frames(tmp_path: pathlib.Path) -> None:
	source = tmp_path / 'example.cif'
	source.write_text('data_example\n')
	prepared_hash = native.sha256(source)
	binary = tmp_path / 'illustrate'
	binary.write_text('renderer fixture')
	out = tmp_path / 'render'
	frame = out / 'frames' / 'frame_000.png'
	frame.parent.mkdir(parents=True)
	frame.write_bytes(b'completed frame')
	manifest = out / 'render.json'
	manifest.write_text('completed render')
	framing = native.fixed_framing(numpy.array([[0., 0., 0.]]))
	source.write_text('data_changed\n')

	with unittest.mock.patch.object(views, 'render_layer') as render:
		with pytest.raises(ValueError, match='Input changed after preparation'):
			views.render_framed_views(binary, source, [views.View([0, 0, 0], [])], out, 30,
				framing, selection={}, prepared_source_sha256=prepared_hash)
	render.assert_not_called()
	assert manifest.read_text() == 'completed render'
	assert frame.read_bytes() == b'completed frame'
