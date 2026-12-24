"""Native rendering, camera geometry and scene colors for the teaching collection."""

import dataclasses
import json
import math
import pathlib
import subprocess

import numpy
import PIL.Image

import protein_animator.delivery as delivery
import protein_animator.native as native

ROOT = native.ROOT
BLUE = [.20, .55, .79]
TEAL = [.10, .67, .62]
GOLD = [1, .68, .16]
ROSE = [.93, .19, .36]
VIOLET = [.54, .39, .79]


def paint(color: list[float], **selector: object) -> dict:
	return {'selector': selector, 'color': color, 'radius': 1.6, 'omit': False}


def pulse(index: int, count: int) -> float:
	"""Ease from zero to one and back without duplicating the loop endpoint."""
	amount = math.sin(math.pi * index / count) ** 2
	return amount


def tint(base: list[float], highlight: list[float], amount: float) -> list[float]:
	"""Blend two native sphere colors without changing the selected atoms."""
	color = [a + (b - a) * amount for a, b in zip(base, highlight)]
	return color


def segment(start: int, end: int) -> dict:
	return {'start': start, 'end': end}


def chains(colors: list[list[float]]) -> list[dict]:
	return [paint(color, chain={'namespace': 'author', 'id': chain})
		for chain, color in zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', colors)]


def face_site(xyz: numpy.ndarray, data: dict, names: tuple[str, ...],
	numbers: tuple[str, ...] = ()) -> list[float]:
	"""Rotate the vector from the centroid to the selected site toward positive Z."""
	site = [i for i, name in enumerate(data['_atom_site.label_comp_id'])
		if name in names and (not numbers or data['_atom_site.auth_seq_id'][i] in numbers)]
	if not site:
		raise ValueError(f'No atoms for {names} {numbers}')
	x, y, z = xyz[site].mean(0) - xyz.mean(0)
	return [float(numpy.degrees(numpy.arctan2(y, numpy.hypot(x, z)))),
		float(numpy.degrees(numpy.arctan2(-x, z))), 0]


def upright(xyz: numpy.ndarray, start: float = 15) -> list[float]:
	"""Align the long principal axis with the vertical raster axis."""
	axis = numpy.linalg.svd(xyz - xyz.mean(0), full_matrices=False)[2][0]
	x, y, z = axis * numpy.sign(axis[0])
	return [start, float(numpy.degrees(numpy.arcsin(z))),
		float(-numpy.degrees(numpy.arctan2(y, x)))]


@dataclasses.dataclass
class View:
	"""One camera pose and its native atom rules, with an optional second exposure."""
	angles: list[float]
	rules: list[dict]
	reveal: tuple[list[dict], float] | None = None


def orbit(angles: list[float], rules: list[dict], count: int, swing: float = 0) -> list[View]:
	"""Turn once, or rock by the given angle on each side of the opening view."""
	views = []
	for i in range(count):
		turn = swing * math.sin(math.tau * i / count) if swing else 360 * i / count
		views.append(View([angles[0] + turn, *angles[1:]], rules))
	return views


def render_layer(binary: pathlib.Path, source: pathlib.Path, scene: dict,
	settings: pathlib.Path, bounds: pathlib.Path, png: pathlib.Path) -> PIL.Image.Image:
	settings.write_text(json.dumps(scene, indent=2) + '\n')
	subprocess.run([binary, source, '--scene', settings, '--output', png,
		'--metadata', bounds], check=True)
	return native.canvas_image(png, bounds, alpha=True)


def crop_frames(frames: pathlib.Path, boxes: list[tuple]) -> list[int]:
	"""Keep the complete motion inside one even, padded frame."""
	left, top = numpy.min(boxes, axis=0)[:2]
	right, bottom = numpy.max(boxes, axis=0)[2:]
	crop = [int(v) for v in (left - 12, top - 12,
		right + 12 + (right - left) % 2, bottom + 12 + (bottom - top) % 2)]
	if min(crop[:2]) < 0 or max(crop[2:]) > 640:
		raise ValueError(f'Insufficient framing margin {crop}')
	for i in range(len(boxes)):
		frame = frames / f'frame_{i:03d}.png'
		with PIL.Image.open(frame) as image:
			image.crop(crop).save(frame)
	return crop


def render_views(binary: pathlib.Path, source: pathlib.Path, xyz: numpy.ndarray,
	views: list[View], out: pathlib.Path, fps: int) -> None:
	"""Keep one origin, framing and union crop across all views and exposures."""
	template = ROOT / 'examples/groel_rotation/oxillustrate.json'
	scene = json.loads(template.read_text())
	scene['background'] = None
	# Use the renderer's scale-aware outline defaults at each molecule's scale.
	del scene['outlines']
	origin, scale, depth = native.fixed_framing(xyz)
	frames, scenes = out / 'frames', out / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(exist_ok=True)
	source_hash, renderer_hash = native.sha256(source), native.sha256(binary)
	boxes = []
	count = len(views)
	for i, view in enumerate(views):
		matrix = numpy.array([native.rotated(e, view.angles) for e in numpy.eye(3)])
		if not numpy.isclose(numpy.linalg.det(matrix), 1):
			raise ValueError('Invalid rotation')
		center = native.rotated(origin, view.angles) + [0, 0, depth]
		scene['orientation'] = view.angles
		scene['framing'] = {'center': center.tolist(), 'scale': scale, 'margin': 30}
		scene['atom_rules'] = view.rules
		frame = frames / f'frame_{i:03d}.png'
		image = render_layer(binary, source, scene, scenes / f'frame_{i:03d}.json',
			scenes / f'bounds_{i:03d}.json', frame)
		if view.reveal:
			focus, amount = view.reveal
			scene['atom_rules'] = focus + [{'selector': {}, 'omit': True}]
			inside = render_layer(binary, source, scene, scenes / f'focus_{i:03d}.json',
				scenes / f'focus_bounds_{i:03d}.json', frame)
			# Blend with premultiplied alpha so the fading shell keeps its original color.
			mix = PIL.Image.blend(image.convert('RGBa'), inside.convert('RGBa'), amount)
			image = mix.convert('RGBA')
		boxes.append(image.getbbox())
		image.save(frame)
	if native.sha256(source) != source_hash or native.sha256(binary) != renderer_hash:
		raise ValueError('Input or renderer changed during rendering. Repeat with stable files.')
	crop = crop_frames(frames, boxes)
	# A shorter rebuild replaces only the numbered outputs from the previous render.
	record = out / 'render.json'
	if record.is_file():
		for i in range(count, json.loads(record.read_text())['frames']):
			(frames / f'frame_{i:03d}.png').unlink(missing_ok=True)
			for name in ('frame', 'bounds', 'focus', 'focus_bounds'):
				(scenes / f'{name}_{i:03d}.json').unlink(missing_ok=True)
	delivery.encode(frames, count, fps)
	size = [crop[2] - crop[0], crop[3] - crop[1]]
	record.write_text(json.dumps({
		'source': source_hash, 'renderer': renderer_hash,
		'selected_atoms': len(xyz), 'crop': crop, 'size': size, 'fps': fps, 'frames': count,
	}, indent=2) + '\n')
