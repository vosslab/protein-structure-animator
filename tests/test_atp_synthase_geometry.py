"""Protect motor framing, rigid rotor motion, fixed housing, and the cutaway."""

import runpy

import numpy


#============================================
def test_motor_basis_follows_ring_head_and_subunit_a() -> None:
	functions = runpy.run_path('examples/atp_synthase_motor/render_oxillustrate.py')
	labels = numpy.array(list('ABCDEFGHIJKLMNOPQRSTUV'))
	data = {
		'_entity_poly.entity_id': list('12345678'),
		'_atom_site.label_entity_id': list('11122234' + '5' * 10 + '6778'),
		'_atom_site.label_atom_id': ['CA'] * len(labels),
	}
	local = numpy.zeros((len(labels), 3))
	# Opposite pairs cancel the XY centroid and tilt even with uneven angles, radii and heights.
	angles = numpy.pi * numpy.array([0., 0.05, 0.4, 0.6, 0.8])
	pairs = numpy.column_stack((3 * numpy.cos(angles), numpy.sin(angles)))
	local[8:18, :2] = numpy.concatenate((pairs, -pairs))
	local[8:18, 2] = [0.4, -0.3, -0.2, 0.1, 0.] * 2
	local[:6] = [-1., 2., 0.5]
	local[-1] = [0.4, 0., 4.]
	center = numpy.array([3., -4., 5.])
	expected_basis = numpy.array([[2, -2, 1], [2, 1, -2], [1, 2, 2]]) / 3
	coordinates = local @ expected_basis.T + center

	origin, basis = functions['motor_basis'](data, coordinates, labels)

	assert numpy.allclose(origin, center)
	assert numpy.allclose(basis, expected_basis)
	assert numpy.isclose(numpy.linalg.det(basis), 1)


#============================================
def test_rigid_rotor_and_fixed_housing() -> None:
	functions = runpy.run_path('examples/atp_synthase_motor/render_oxillustrate.py')
	points = numpy.array([[2., 1., 7.], [-3., 2., 4.], [4., -1., 2.]])
	rotor = numpy.array([True, True, False])
	move = functions['rotor_frame']
	for index in range(126):
		moved = move(points, rotor, index)
		assert numpy.array_equal(moved[~rotor], points[~rotor])
		assert numpy.allclose(numpy.linalg.norm(moved[0] - moved[1]), numpy.sqrt(35))
		assert numpy.allclose(moved[rotor, 2], points[rotor, 2])
	assert numpy.allclose(move(points, rotor, 125), points)
	assert not numpy.allclose(move(points, rotor, 124)[rotor], points[rotor])


#============================================
def test_cutaway_preserves_rotor_and_camera_distance() -> None:
	functions = runpy.run_path('examples/atp_synthase_motor/render_oxillustrate.py')
	points = numpy.array([[0., 4., 2.], [0., 4., 2.], [3., -2., 1.]])
	rotor = numpy.array([True, False, False])
	assert functions['cutaway_mask'](points, rotor).tolist() == [True, False, True]
	view = functions['camera_coordinates'](points)
	assert numpy.allclose(numpy.linalg.norm(view[0] - view[2]), numpy.sqrt(46))
	assert numpy.allclose(numpy.linalg.det(functions['camera_coordinates'](numpy.eye(3))), 1)
