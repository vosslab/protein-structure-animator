"""Native rendering, camera geometry and scene colors for the teaching collection."""

import math
import shutil
import pathlib
import dataclasses

import numpy
import PIL.Image

import protein_animator.delivery as delivery
import protein_animator.native as native
import protein_animator.structures as structures

BLUE = [.20, .55, .79]
TEAL = [.10, .67, .62]
GOLD = [1, .68, .16]
ROSE = [.93, .19, .36]
VIOLET = [.54, .39, .79]


def paint(color: list[float], *, radius: float = 1.6, **selector: object) -> dict:
	"""Set the color and display radius of atoms that match the selector."""
	rule = {'selector': selector, 'color': color, 'radius': radius, 'omit': False}
	return rule


#============================================
def paint_ca(color: list[float], chain: str, radius: float, *,
	namespace: str | None = None, **selector: object) -> dict:
	"""Paint polymer C-alpha sites in a chain using the native author namespace by default."""
	chain_selector = {'id': chain} if namespace is None else {'namespace': namespace, 'id': chain}
	rule = paint(color, radius=radius, chain=chain_selector, kind='polymer', atom_name='CA',
		**selector)
	return rule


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


def chains(colors: list[list[float]], **selector: object) -> list[dict]:
	"""Paint successive author chains from A, applying the same qualifiers to each."""
	rules = [paint(color, chain={'namespace': 'author', 'id': chain}, **selector)
		for chain, color in zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', colors)]
	return rules


#============================================
def face_site(xyz: numpy.ndarray, site_xyz: numpy.ndarray,
	*other_sites: numpy.ndarray) -> list[float]:
	"""Face the combined atom centroid of one or more sites toward positive Z."""
	site = numpy.concatenate((site_xyz, *other_sites))
	x, y, z = site.mean(0) - xyz.mean(0)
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


#============================================
def return_views(start: list[float], peak: list[float], rules: list[dict],
	count: int) -> list[View]:
	"""Ease to the authored native Euler angles and back without wrapping them."""
	views = []
	for i in range(count):
		amount = pulse(i, count)
		angles = [a + amount * (b - a) for a, b in zip(start, peak, strict=True)]
		views.append(View(angles, rules))
	return views


#============================================
def reveal(views: list[View], focus: list[dict], amount: float, *,
	pulsed: bool = False) -> list[View]:
	"""Keep the same focus across views at fixed strength or ease it in and out."""
	focused = []
	for i, view in enumerate(views):
		strength = amount * pulse(i, len(views)) if pulsed else amount
		focused.append(dataclasses.replace(view, reveal=(focus, strength)))
	return focused


#============================================
def render_layer(binary: pathlib.Path, source: pathlib.Path, scene: dict,
	settings: pathlib.Path, bounds: pathlib.Path, png: pathlib.Path) -> PIL.Image.Image:
	native.render_frame(binary, source, scene, settings, bounds, png)
	return native.canvas_image(png, bounds, alpha=True)


def crop_frames(frames: pathlib.Path, boxes: dict[int, tuple], count: int) -> list[int]:
	"""Keep the complete motion inside one even, padded frame."""
	bounds = list(boxes.values())
	left, top = numpy.min(bounds, axis=0)[:2]
	right, bottom = numpy.max(bounds, axis=0)[2:]
	crop = [int(v) for v in (left - 12, top - 12,
		right + 12 + (right - left) % 2, bottom + 12 + (bottom - top) % 2)]
	if min(crop[:2]) < 0 or max(crop[2:]) > native.CANVAS_SIZE:
		raise ValueError(f'Insufficient framing margin {crop}')
	for i in range(count):
		frame = frames / f'frame_{i:03d}.png'
		if i not in boxes:
			# Held frames share the previous pose and its already-cropped pixels.
			shutil.copyfile(frames / f'frame_{i - 1:03d}.png', frame)
			continue
		with PIL.Image.open(frame) as image:
			image.crop(crop).save(frame)
	return crop


#============================================
def _max_atom_radius(views: list[View]) -> float:
	"""Bound native defaults and custom radii across every exposure."""
	maximum = native.DEFAULT_MAX_ATOM_RADIUS
	for view in views:
		reveal_rules = view.reveal[0] if view.reveal is not None else []
		for rule in (*view.rules, *reveal_rules):
			radius = rule.get('radius')
			if radius is not None and not rule.get('omit'):
				maximum = max(maximum, radius)
	return maximum


#============================================
def render_views(binary: pathlib.Path, structure: structures.Structure, views: list[View],
	fps: int) -> None:
	"""Frame the deposited coordinates and render with one fixed camera origin."""
	if structure.omissions:
		omissions = [{'selector': {'residue_name': name}, 'omit': True}
			for name in structure.omissions]
		# Native rules use the first match, so broad colors follow the exclusions.
		prepared = []
		for view in views:
			exposure = view.reveal
			if exposure is not None:
				focus, amount = exposure
				exposure = (omissions + focus, amount)
			prepared.append(View(view.angles, omissions + view.rules, exposure))
		views = prepared
	selection = {'selected_atoms': len(structure.xyz), 'deposit_id': structure.deposit.stem,
		'deposit_sha256': structure.deposit_sha256}
	framing = native.fixed_framing(structure.xyz, max_atom_radius=_max_atom_radius(views))
	source_sha256 = structure.prepare_native_input()
	render_framed_views(binary, structure.source, views, structure.out, fps,
		framing, selection=selection, prepared_source_sha256=source_sha256)


#============================================
def _gallery_scene(assembly: str | None) -> dict:
	"""Set the teaching gallery's fixed defaults for native raster scenes."""
	return {
		'width': native.CANVAS_SIZE, 'height': native.CANVAS_SIZE, 'dpi': 300,
		'model': structures.RENDER_MODEL, 'assembly': assembly, 'translation': [0, 0, 0],
		'background': None,
		'fog': {'color': [1, 1, 1], 'front': 1, 'back': 1},
		'shadows': {'enabled': True, 'decrement': 0.0023, 'slope': 2,
			'threshold': 1, 'brightness_floor': 0.2},
	}


#============================================
def render_framed_views(binary: pathlib.Path, source: pathlib.Path, views: list[View],
	out: pathlib.Path, fps: int, framing: tuple[numpy.ndarray, float, float], *,
	selection: dict, prepared_source_sha256: str, assembly: str | None = None,
	image_max_side: int | None = None, output_stem: pathlib.Path | None = None) -> None:
	"""Keep one origin, framing and union crop across all views and exposures."""
	if native.sha256(source) != prepared_source_sha256:
		raise ValueError(f'Input changed after preparation: {source}. Prepare the structure again.')
	renderer_hash = native.sha256(binary)
	delivery.invalidate_render(out)
	scene = _gallery_scene(assembly)
	frames, scenes = out / 'frames', out / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(exist_ok=True)
	boxes = {}
	count = len(views)
	for i, view in enumerate(views):
		if i and view == views[i - 1]:
			names = ('frame', 'bounds', 'focus', 'focus_bounds') if view.reveal else ('frame', 'bounds')
			for name in names:
				shutil.copyfile(scenes / f'{name}_{i - 1:03d}.json', scenes / f'{name}_{i:03d}.json')
			continue
		scene['orientation'] = view.angles
		scene['framing'] = native.fixed_pose(view.angles, framing)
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
		box = image.getbbox()
		if box is None:
			raise ValueError(f'Empty native frame {i}')
		boxes[i] = box
		image.save(frame)
	if native.sha256(source) != prepared_source_sha256 or native.sha256(binary) != renderer_hash:
		raise ValueError('Input or renderer changed during rendering. Repeat with stable files.')
	crop = crop_frames(frames, boxes, count)
	delivery.prune_numbered_files(frames, count)
	delivery.prune_numbered_files(scenes, count,
		stems=('frame', 'bounds', 'focus', 'focus_bounds'), suffix='.json')
	delivery.encode(frames, count, fps, image_max_side=image_max_side, output_stem=output_stem)
	size = [crop[2] - crop[0], crop[3] - crop[1]]
	manifest = {
		'source': prepared_source_sha256, 'renderer': renderer_hash, **selection,
		'crop': crop, 'size': size, 'fps': fps, 'frames': count,
	}
	if assembly is not None:
		manifest.update(assembly=assembly, model=scene['model'])
	delivery.publish_render(out, manifest)
