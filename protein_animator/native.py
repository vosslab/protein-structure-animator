"""Geometry, native crop restoration and source checks for illustrated rotations."""

import hashlib
import json
import pathlib
import subprocess

import numpy
import PIL.Image

ROOT = pathlib.Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'],
	cwd=pathlib.Path(__file__).parent, text=True).strip())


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
def fixed_framing(coordinates: numpy.ndarray) -> tuple[numpy.ndarray, float, float]:
	"""Bound every rotation by one sphere, including the largest native atom radius."""
	origin = (coordinates.min(axis=0) + coordinates.max(axis=0)) / 2
	radius = float(numpy.linalg.norm(coordinates - origin, axis=1).max()) + 1.8
	# Thirty pixels leave room for native outlines; positive z surfaces are clipped.
	scale = (640 / 2 - 30) / radius
	depth = radius + 1
	return origin, scale, depth


#============================================
def sha256(filename: pathlib.Path) -> str:
	"""Identify the actual input, executable and retained scene."""
	digest = hashlib.sha256(filename.read_bytes()).hexdigest()
	return digest


#============================================
def canvas_image(filename: pathlib.Path, bounds_path: pathlib.Path, alpha: bool) -> PIL.Image.Image:
	"""Reinsert the native trimmed pixels at their original raster position."""
	bounds = json.loads(bounds_path.read_text())
	canvas = tuple(bounds['canvas'])
	left, top = bounds['crop_origin']
	with PIL.Image.open(filename) as image:
		if canvas != (640, 640) or left < 0 or top < 0:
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
