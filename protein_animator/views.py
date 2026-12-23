"""Native rendering, camera geometry and scene colors for the teaching collection."""

import json
import pathlib
import subprocess

import numpy
import PIL.Image

import protein_animator.native as native
import protein_animator.delivery as delivery

ROOT = native.ROOT
BLUE = [.20, .55, .79]
TEAL = [.10, .67, .62]
GOLD = [1, .68, .16]
ROSE = [.93, .19, .36]
VIOLET = [.54, .39, .79]


def paint(color: list[float], **selector: object) -> dict:
	return {'selector': selector, 'color': color, 'radius': 1.6, 'omit': False}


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


def orient(scene: dict, angles: list[float], origin: numpy.ndarray, scale: float,
	depth: float, i: int, count: int, swing: float) -> None:
	"""Update the camera and preserve the rotation origin for this frame."""
	turn = 360 * i / count
	if swing:
		turn = float(swing * numpy.sin(numpy.radians(turn)))
	view = [angles[0] + turn, *angles[1:]]
	matrix = numpy.array([native.rotated(e, view) for e in numpy.eye(3)])
	if not numpy.isclose(numpy.linalg.det(matrix), 1):
		raise ValueError('Invalid rotation')
	center = native.rotated(origin, view) + [0, 0, depth]
	scene['orientation'] = view
	scene['framing'] = {'center': center.tolist(), 'scale': scale, 'margin': 30}


def crop_frames(frames: pathlib.Path, boxes: list[tuple]) -> list[int]:
	"""Keep the complete motion inside one even, padded frame."""
	left, top = numpy.min(boxes, axis=0)[:2]
	right, bottom = numpy.max(boxes, axis=0)[2:]
	crop = [int(v) for v in (left - 12, top - 12,
		right + 12 + (right - left) % 2, bottom + 12 + (bottom - top) % 2)]
	if min(crop[:2]) < 0 or max(crop[2:]) > 640:
		raise ValueError(f'Insufficient framing margin {crop}')
	for frame in frames.glob('frame_*.png'):
		with PIL.Image.open(frame) as image:
			image.crop(crop).save(frame)
	return crop


def render_views(binary: pathlib.Path, source: pathlib.Path, xyz: numpy.ndarray,
	angles: list[float], rules: list[dict], out: pathlib.Path, count: int, fps: int,
	swing: float = 0) -> None:
	"""Keep a single origin and union crop across a turn or a rocking view."""
	template = ROOT / 'examples/groel_rotation/oxillustrate.json'
	scene = json.loads(template.read_text())
	scene.update(background=None, atom_rules=rules)
	origin, scale, depth = native.fixed_framing(xyz)
	frames, scenes = out / 'frames', out / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(exist_ok=True)
	source_hash, renderer_hash = native.sha256(source), native.sha256(binary)
	boxes = []
	for i in range(count):
		orient(scene, angles, origin, scale, depth, i, count, swing)
		settings = scenes / f'frame_{i:03d}.json'
		settings.write_text(json.dumps(scene, indent=2) + '\n')
		bounds = scenes / f'bounds_{i:03d}.json'
		frame = frames / f'frame_{i:03d}.png'
		subprocess.run([binary, source, '--scene', settings, '--output', frame,
			'--metadata', bounds], check=True)
		native.restore_canvas(frame, bounds, alpha=True)
		with PIL.Image.open(frame) as image:
			boxes.append(image.getbbox())
	if native.sha256(source) != source_hash or native.sha256(binary) != renderer_hash:
		raise ValueError('Input or renderer changed during rendering. Repeat with stable files.')
	crop = crop_frames(frames, boxes)
	delivery.encode(frames, count, fps)
	size = [crop[2] - crop[0], crop[3] - crop[1]]
	(out / 'render.json').write_text(json.dumps({
		'source': source_hash, 'renderer': renderer_hash,
		'selected_atoms': len(xyz), 'crop': crop, 'size': size, 'fps': fps, 'frames': count,
	}, indent=2) + '\n')
