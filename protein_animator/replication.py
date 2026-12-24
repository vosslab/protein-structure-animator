"""Shared classroom drawing primitives for bacterial DNA replication."""

import collections.abc
import json
import math
import pathlib

import protein_animator.delivery as delivery
import protein_animator.native as native
import protein_animator.replication_proteins as replication_proteins
import protein_animator.structures as structures
import protein_animator.svg as svg

FPS = 20
REPLAY_SECONDS = 1
Protein = collections.abc.Callable[[str, float], str]
Frame = collections.abc.Callable[[float, Protein], str]

PITCH = 182
CY, RADIUS = 290, 46
GROOVE_ANGLE = math.radians(32)
FORK_RADIUS = RADIUS * math.cos(GROOVE_ANGLE)
BLUE = ('#113e77', '#288cdb', '#93dbff')
TEAL = ('#01534f', '#12b5a3', '#8df1db')

def ease(x: float, start: float, end: float) -> float:
	u = min(1, max(0, (x - start) / (end - start)))
	amount = u * u * (3 - 2 * u)
	return amount


def ribbon(points: list[tuple[int, float]], palette: tuple[str, str, str],
	*, join_start: bool = False, join_end: bool = False) -> str:
	"""Outline a single strand with a narrow highlight on its upper edge."""
	ink, color, light = palette
	coords = [f'{x},{CY - y:.1f}' for x, y in points]
	# At crossings the highlight extends past the outline, hiding the two joins.
	start = 4 if join_start else 0
	end = len(coords) - (4 if join_end else 0)
	edge = ' '.join(coords[start:end])
	fill = ' '.join(coords[start // 2:end + 2])
	art = f'<polyline points="{edge}" stroke="{ink}" stroke-width="25"/>'
	art += f'<polyline points="{fill}" stroke="{color}" stroke-width="19"/>'
	art += f'<polyline points="{" ".join(coords)}" stroke="{light}"'
	art += ' stroke-width="4" transform="translate(0 -4)"/>'
	return art


def strands(blue: list[tuple[int, float]], teal: list[tuple[int, float]],
	segments: list[tuple[float, float, float]]) -> str:
	"""Draw the base halves and alternate foreground arcs for each run of turns."""
	art = '<g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="11">'
	for (x, upper), (_, lower) in zip(blue[5::9], teal[5::9]):
		# Paired bases meet halfway between the projected backbones, off the axis.
		span = min(FORK_RADIUS, (upper - lower) / 2)
		for offset, length, color in ((upper, span, '#76bce9'), (lower, -span, '#59ccbc')):
			art += f'<path d="M{x} {CY - offset:.1f}v{length:.1f}" stroke="{color}"/>'
	art += ribbon(teal, TEAL) + ribbon(blue, BLUE)
	# Redraw the nearer teal arcs using exactly the same points as the continuous path.
	art += '<g stroke-linecap="butt">'
	for start, end, spacing in segments:
		middle = start + .75 * spacing
		while middle < end:
			arc = [(x, y) for x, y in teal if abs(x - middle) < spacing / 6]
			art += ribbon(arc, TEAL, join_start=True, join_end=True)
			middle += spacing
	art += '</g></g>'
	return art


def enzyme(settings: pathlib.Path, binary: pathlib.Path, source: pathlib.Path, tilt: float,
	pose: replication_proteins.Pose) -> str:
	"""Project a pose from its arrival camera to its reviewed bound camera."""
	rotation = [angle + change * tilt for angle, change in zip(
		pose.rotation, pose.tilt_delta, strict=True)]
	rules = []
	for chain, color in zip(pose.chains, pose.colors, strict=True):
		selector = {'chain': {'id': chain}, 'kind': 'polymer', 'atom_name': 'CA'}
		rules.append({'selector': selector, 'color': color, 'radius': pose.radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	scene = {'width': 520, 'height': 520, 'orientation': rotation,
		'framing': {'scale': pose.scale}, 'fog': {'front': 1, 'back': .85}, 'atom_rules': rules}
	if pose.assembly is not None:
		scene['assembly'] = pose.assembly
	art = svg.protein(binary, source, settings, pose.pivot, scene)
	return art


def label(text: str, x: float, y: float, size: int, color: str) -> str:
	art = f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}"'
	art += f' stroke="white" stroke-width="6" paint-order="stroke">{text}</text>'
	return art


def document(body: str, title: str, description: str, definitions: str = '') -> str:
	"""Wrap an illustration in the fixed accessible classroom SVG canvas."""
	art = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
	art += ' width="1280" height="640" viewBox="0 0 1280 640" text-anchor="middle"'
	art += ' font-family="Atkinson Hyperlegible Next, sans-serif" font-weight="bold"'
	art += ' stroke-linejoin="round"><title>' + title + '</title><desc>' + description + '</desc>'
	art += '<defs>' + definitions + '</defs>' + body + '</svg>'
	return art


def caption(t: float, cues: list[tuple[float, str]]) -> str:
	"""Render the latest teaching cue in the fixed bottom-caption position."""
	text = next(text for start, text in reversed(cues) if t >= start)
	art = label(text, 640, 606, 38, '#152d45')
	return art


def place(art: str, x: float, y: float, scale: float = 1, angle: float = 0,
	opacity: float = 1) -> str:
	"""Place one protein drawing without making each builder repeat SVG transforms."""
	placed = f'<g opacity="{opacity:.3f}" transform="translate({x:.3f} {y:.3f})'
	placed += f' rotate({angle:.3f}) scale({scale:.4f})">' + art + '</g>'
	return placed


def replay(t: float, seconds: int, scene: Frame, protein: Protein) -> str:
	"""Fade to transparent during the final second before restarting the scene."""
	if t <= seconds - REPLAY_SECONDS:
		art = scene(t, protein)
	else:
		center = seconds - REPLAY_SECONDS / 2
		opacity = ease(abs(t - center), 0, REPLAY_SECONDS / 2)
		moment = seconds - REPLAY_SECONDS if t < center else 0
		art = f'<g opacity="{opacity:.3f}">' + scene(moment, protein) + '</g>'
	return art


def validate_stills(stills: dict[int, str], fallback: str, count: int) -> int:
	"""Reject ambiguous still delivery names before native pose files are rendered."""
	items = list(stills.items())
	if not items:
		raise ValueError('A replication animation needs at least one editable still.')
	names = [name for _, name in items]
	if len(names) != len(set(names)):
		raise ValueError('Editable still names must be unique.')
	if names.count(fallback) != 1:
		raise ValueError('The SVG fallback must name exactly one editable still.')
	for index, name in items:
		if not isinstance(index, int) or not 0 <= index < count:
			raise ValueError('Editable still frames must be inside the animation.')
		if pathlib.PurePath(name).name != name or pathlib.Path(name).suffix != '.svg':
			raise ValueError(f'Invalid editable still name: {name}')
		if name == 'animation.svg' or name in {pose + '.svg' for pose in replication_proteins.POSES}:
			raise ValueError(f'Editable still would overwrite a native pose: {name}')
	still = next(index for index, name in items if name == fallback)
	if still % 2:
		raise ValueError('The SVG fallback must be a sampled animation frame.')
	return still


def build(binary: pathlib.Path, output: pathlib.Path, seconds: int, frame: Frame,
	document: collections.abc.Callable[[str], str], stills: dict[int, str], fallback: str) -> None:
	"""Compose each frame once. Reuse its referenced poses for raster and vector delivery."""
	count = seconds * FPS
	still = validate_stills(stills, fallback, count)
	frames = output / 'frames'
	frames.mkdir(parents=True, exist_ok=True)
	renderer = native.sha256(binary)
	sources = {}
	source_hashes = {}
	samples = []
	vector = {}
	current = {}
	still_scenes = {}

	poses = {}
	pose_files = {}
	pose_sources = {}

	def prepare_source(pose_name: str) -> replication_proteins.Pose:
		"""Resolve and hash every input before its first use in a rendered frame."""
		pose = replication_proteins.POSES[pose_name]
		if pose.code not in sources:
			source = structures.original(pose.code)
			sources[pose.code] = source
			source_hashes[pose.code] = native.sha256(source)
		return pose

	def protein(pose_name: str, tilt: float) -> str:
		pose = prepare_source(pose_name)
		# Distinct native files and SVG identifiers for each sampled orientation.
		key = (pose_name, tilt)
		if key not in poses:
			name = pose_name if tilt == 1 else f'{pose_name}-{len(poses)}'
			settings = output / f'{name}.json'
			poses[key] = name, enzyme(settings, binary, sources[pose.code], tilt, pose)
			pose_files[name] = pose.code
			pose_sources[pose_name] = pose.code
		name, drawing = poses[key]
		current[name] = drawing
		return f'<use xlink:href="#p{name}"/>'

	for i in range(count):
		current.clear()
		body = frame(i / FPS, protein)
		if i % 2 == 0:
			samples.append(body)
			vector.update(current)
		scene = document('<defs>' + ''.join(current.values()) + '</defs>' + body)
		if i in stills:
			still_scenes[stills[i]] = scene
		svg.render(scene, frames / f'frame_{i:03d}.png')
	if native.sha256(binary) != renderer:
		raise ValueError('The renderer changed during frame rendering.')
	for code, source in sources.items():
		if structures.original(code) != source or native.sha256(source) != source_hashes[code]:
			raise ValueError(f'The input changed during frame rendering: {code}')
	collisions = set(still_scenes).intersection(f'{name}.svg' for name in pose_files)
	if collisions:
		raise ValueError(f'Editable still would overwrite a native pose: {sorted(collisions)[0]}')
	for name, scene in still_scenes.items():
		(output / name).write_text(scene)
	animation = svg.loop(list(vector.values()), samples, seconds, still // 2)
	(output / 'animation.svg').write_text(document(animation))
	delivery.encode(frames, count, FPS, poster_frame=still)
	record = {'sources': source_hashes, 'poses': pose_sources, 'native_pose_files': pose_files,
		'renderer': renderer, 'frames': count, 'fps': FPS, 'size': [1280, 640],
		'preview_frame': still, 'editable_stills': {name: index for index, name in stills.items()}}
	(output / 'render.json').write_text(json.dumps(record, indent=2) + '\n')
