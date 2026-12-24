"""Rigid camera poses for one elementary icosahedral symmetry triangle."""

import numpy
import scipy.spatial.transform


def _symmetry_triangle(rotations: numpy.ndarray) -> numpy.ndarray:
	"""Select an incident vertex, edge midpoint and face center in file coordinates."""
	if rotations.shape != (60, 3, 3) or not numpy.isfinite(rotations).all():
		raise ValueError('Expected 60 finite icosahedral rotation matrices')
	if numpy.any(numpy.linalg.det(rotations) <= 0):
		raise ValueError('Expected proper icosahedral rotation matrices')

	# Some deposited operations were expressed in a rounded frame. Take the
	# nearest proper rotations for the camera calculation.
	left, _, right = numpy.linalg.svd(rotations)
	ops = scipy.spatial.transform.Rotation.from_matrix(left @ right)
	vectors = ops.as_rotvec()
	angles = numpy.linalg.norm(vectors, axis=1)
	# Allow for residual rounding after projection.
	tolerance = 1e-5
	classes = numpy.isclose(angles[:, None], numpy.radians([0, 72, 120, 144, 180]),
		atol=tolerance, rtol=0)
	if tuple(classes.sum(axis=0)) != (1, 12, 20, 12, 15):
		raise ValueError('Unexpected rotation angles for an icosahedral group')

	# Operator order breaks ties between symmetry-equivalent directions.
	first_five = numpy.flatnonzero(classes[:, 1])[0]
	vertex = vectors[first_five] / angles[first_five]
	axis_groups = {}
	for fold, angle_class in ((2, 4), (3, 2)):
		mask = classes[:, angle_class]
		axes = vectors[mask] / angles[mask, None]
		axes[axes @ vertex < 0] *= -1
		axis_groups[fold] = axes

	# Cosines from an icosahedron with vertices (0, +/-1, +/-phi)
	# and their cyclic coordinate permutations.
	phi = (1 + numpy.sqrt(5)) / 2
	vertex_to_edge = phi / numpy.sqrt(phi + 2)
	vertex_to_face = numpy.sqrt((3 * phi + 2) / (3 * (phi + 2)))
	edge_to_face = vertex_to_face / vertex_to_edge
	edges = axis_groups[2]
	edges = edges[numpy.isclose(edges @ vertex, vertex_to_edge, atol=tolerance, rtol=0)]
	if len(edges) == 0:
		raise ValueError('No adjacent icosahedral edge axis')
	edge = edges[0]
	faces = axis_groups[3]
	incident = numpy.isclose(faces @ vertex, vertex_to_face, atol=tolerance, rtol=0)
	incident &= numpy.isclose(faces @ edge, edge_to_face, atol=tolerance, rtol=0)
	# Keep the same winding in every file by choosing one side of the edge.
	incident &= faces @ numpy.cross(vertex, edge) > 0
	if not incident.any():
		raise ValueError('No adjacent icosahedral face axis')
	triangle = numpy.array([vertex, edge, faces[incident][0]])
	return triangle


#============================================
def symmetry_views(rotations: numpy.ndarray) -> dict[int, numpy.ndarray]:
	"""Return proper world-to-camera matrices looking down the 5, 2 and 3 axes."""
	axes = _symmetry_triangle(rotations)
	vertex, edge, _ = axes
	# Start with the edge direction to the right and the vertex toward +Z.
	right = edge - (vertex @ edge) * vertex
	right /= numpy.linalg.norm(right)
	start = scipy.spatial.transform.Rotation.from_matrix(
		numpy.array([right, numpy.cross(vertex, right), vertex]))
	transported = [start]
	tilts = []
	for source, target in zip(axes, numpy.roll(axes, -1, axis=0), strict=True):
		axis = numpy.cross(source, target)
		sine = numpy.linalg.norm(axis)
		tilt = numpy.arctan2(sine, source @ target)
		step = scipy.spatial.transform.Rotation.from_rotvec(axis * (tilt / sine))
		transported.append(transported[-1] * step.inv())
		tilts.append(tilt)

	# Parallel transport accumulates a roll around the closed triangle. Share
	# the correction across all three legs in proportion to their angular length.
	closing_roll = (start * transported[-1].inv()).as_rotvec()[2]
	progress = numpy.array([0, tilts[0], tilts[0] + tilts[1]]) / sum(tilts)
	corrections = scipy.spatial.transform.Rotation.from_rotvec(
		numpy.outer(progress, [0, 0, closing_roll]))
	views = {fold: (correction * pose).as_matrix()
		for fold, correction, pose in zip((5, 2, 3), corrections, transported[:-1], strict=True)}
	return views


#============================================
def tour(rotations: numpy.ndarray, hold: int, turns: tuple[int, int, int]
		) -> list[tuple[list[float], int | None]]:
	"""Sample held views and eased turns as native XYZ angles in degrees."""
	if hold < 0 or any(count < 0 for count in turns):
		raise ValueError('Frame counts must be nonnegative')
	views = symmetry_views(rotations)
	frames = []
	for start, stop, count in zip((5, 2, 3), (2, 3, 5), turns, strict=True):
		endpoints = scipy.spatial.transform.Rotation.from_matrix([views[start], views[stop]])
		# Intrinsic XYZ equals the native order of fixed-axis Z, Y, X rotations.
		orientation = endpoints[0].as_euler('XYZ', degrees=True).tolist()
		frames.extend((orientation.copy(), start) for _ in range(hold))
		if count:
			time = numpy.arange(1, count + 1) / (count + 1)
			eased = time * time * (3 - 2 * time)
			interpolate = scipy.spatial.transform.Slerp([0, 1], endpoints)
			interior = interpolate(eased).as_euler('XYZ', degrees=True)
			frames.extend((pose, None) for pose in interior.tolist())
	return frames
