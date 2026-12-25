"""Geometry, native crop restoration and source checks for illustrated rotations."""

import io
import json
import hashlib
import pathlib
import subprocess

import numpy
import PIL.Image

ROOT = pathlib.Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'],
	cwd=pathlib.Path(__file__).parent, text=True).strip())
CANVAS_SIZE = 640
FRAMING_MARGIN = 30
# The native scene's elemental radii reach 1.8 Angstroms for sulfur and iron.
DEFAULT_MAX_ATOM_RADIUS = 1.8


def rotated(point: numpy.ndarray, orientation: list[float]) -> numpy.ndarray:
	"""Apply the native positive-angle column rotations, Z then Y then X."""
	x, y, z = point
	for axis in (2, 1, 0):
		sine, cosine = numpy.sin(numpy.radians(orientation[axis])), numpy.cos(
			numpy.radians(orientation[axis]))
		if axis == 2:
			x, y = cosine * x - sine * y, sine * x + cosine * y
		elif axis == 1:
			x, z = cosine * x + sine * z, -sine * x + cosine * z
		else:
			y, z = cosine * y - sine * z, sine * y + cosine * z
	result = numpy.array([x, y, z])
	return result


#============================================
def fixed_framing(coordinates: numpy.ndarray, *,
	max_atom_radius: float = DEFAULT_MAX_ATOM_RADIUS) -> tuple[numpy.ndarray, float, float]:
	"""Bound every rotation by one sphere, padded by the supplied maximum atom radius."""
	origin = (coordinates.min(axis=0) + coordinates.max(axis=0)) / 2
	extent = float(numpy.linalg.norm(coordinates - origin, axis=1).max()) + max_atom_radius
	return sphere_framing(origin, extent)


#============================================
def sphere_framing(origin: numpy.ndarray, extent: float) -> tuple[numpy.ndarray, float, float]:
	"""Fit an enclosing sphere in the native canvas and behind the clipping plane."""
	# The margin leaves room for native outlines. Positive z surfaces are clipped.
	scale = (CANVAS_SIZE / 2 - FRAMING_MARGIN) / extent
	depth = extent + 1
	return origin, scale, depth


#============================================
def fixed_pose(orientation: list[float],
	framing: tuple[numpy.ndarray, float, float]) -> dict:
	"""Map the fixed molecular origin to the native camera at this orientation."""
	origin, scale, depth = framing
	matrix = numpy.array([rotated(axis, orientation) for axis in numpy.eye(3)])
	if not numpy.isclose(numpy.linalg.det(matrix), 1):
		raise ValueError('Invalid rotation')
	center = rotated(origin, orientation) + [0, 0, depth]
	pose = {'center': center.tolist(), 'scale': scale, 'margin': FRAMING_MARGIN}
	return pose


#============================================
def sha256(filename: pathlib.Path) -> str:
	"""Identify the actual input, executable and retained scene."""
	digest = hashlib.sha256(filename.read_bytes()).hexdigest()
	return digest


#============================================
def render_frame(binary: pathlib.Path, source: pathlib.Path, scene: dict,
	settings: pathlib.Path, bounds: pathlib.Path, png: pathlib.Path, *,
	log: io.TextIOBase | None = None) -> None:
	"""Write a native scene and retain its rendered crop and canvas metadata."""
	settings.write_text(json.dumps(scene, indent=2) + '\n')
	subprocess.run([binary, source, '--scene', settings, '--output', png, '--metadata', bounds],
		check=True, stdout=log, stderr=log)


#============================================
def canvas_image(filename: pathlib.Path, bounds_path: pathlib.Path, alpha: bool, *,
	expected_size: int = CANVAS_SIZE) -> PIL.Image.Image:
	"""Reinsert the native trimmed pixels at their original raster position."""
	bounds = json.loads(bounds_path.read_text())
	canvas = tuple(bounds['canvas'])
	left, top = bounds['crop_origin']
	with PIL.Image.open(filename) as image:
		if canvas != (expected_size, expected_size) or left < 0 or top < 0:
			raise ValueError(f'Unexpected native canvas metadata: {bounds}')
		if left + image.width > canvas[0] or top + image.height > canvas[1]:
			raise ValueError(f'Native crop exceeds its canvas: {bounds}, {image.size}')
		background = (0, 0, 0, 0) if alpha else (255, 255, 255)
		frame = PIL.Image.new('RGBA' if alpha else 'RGB', canvas, background)
		# No mask: copying straight RGBA preserves the native coverage exactly.
		frame.paste(image.convert('RGBA'), (left, top))
	return frame


#============================================
def restore_canvas(filename: pathlib.Path, bounds_path: pathlib.Path, alpha: bool) -> None:
	frame = canvas_image(filename, bounds_path, alpha)
	frame.save(filename, dpi=(300, 300))
