"""Compose illustrated replication chapters and their shared drawing primitives."""

import math
import pathlib
import dataclasses
import collections.abc

import protein_animator.delivery as delivery
import protein_animator.motion as motion
import protein_animator.native as native
import protein_animator.replication_proteins as replication_proteins
import protein_animator.structures as structures
import protein_animator.svg as svg

FPS = 20
WIDTH, HEIGHT = 1280, 640
REPLAY_SECONDS = 1
_VECTOR_FRAME_STEP = 2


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
	for chain, first, last, color in pose.accents:
		selector = {'chain': {'id': chain}, 'kind': 'polymer', 'atom_name': 'CA',
			'residue_range': {'start': first, 'end': last}}
		rules.append({'selector': selector, 'color': color, 'radius': pose.radius, 'omit': False})
	for chain, color in zip(pose.chains, pose.colors, strict=True):
		selector = {'chain': {'id': chain}, 'kind': 'polymer', 'atom_name': 'CA'}
		rules.append({'selector': selector, 'color': color, 'radius': pose.radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	scene = {'width': pose.viewport_size, 'height': pose.viewport_size, 'orientation': rotation,
		'framing': {'scale': pose.scale}, 'fog': {'front': 1, 'back': .85}, 'atom_rules': rules}
	if pose.assembly is not None:
		scene['assembly'] = pose.assembly
	art = svg.protein(binary, source, settings, pose.pivot, scene, check_viewbox=True)
	return art


class Protein:
	"""Render and retain the native protein drawings for one replication chapter."""

	def __init__(self, binary: pathlib.Path, output: pathlib.Path) -> None:
		self.binary = binary
		self.output = output
		self.sources = {}
		self.source_hashes = {}
		self.drawings = {}
		self.native_names = set()
		self.pose_files = {}
		self.pose_sources = {}
		self.prepared_motions = {}
		self.motion_samples = {}
		self.current = {}
		self.frame_index = -1

	def begin_frame(self, frame_index: int) -> None:
		"""Start collecting the native definitions used by one animation frame."""
		self.frame_index = frame_index
		self.current.clear()

	def definitions(self) -> str:
		"""Return the native definitions referenced by the current frame."""
		art = ''.join(self.current.values())
		return art

	def verify(self) -> None:
		"""Confirm that retained sources and generated native handoffs are unchanged."""
		for code, source in self.sources.items():
			if structures.original(code) != source or native.sha256(source) != self.source_hashes[code]:
				raise ValueError(f'The input changed during frame rendering: {code}')
		for name, sample in self.motion_samples.items():
			filename = self.output / sample['filename']
			if native.sha256(filename) != sample['sha256']:
				raise ValueError(f'The native motion handoff changed during rendering: {name}')

	def record(self) -> dict:
		"""Return the pose and motion provenance for the chapter render record."""
		record = {
			'sources': self.source_hashes,
			'poses': self.pose_sources,
			'native_pose_files': self.pose_files,
			'motions': {name: prepared.record for name, prepared in self.prepared_motions.items()},
			'motion_samples': self.motion_samples,
		}
		return record

	def __call__(self, pose_name: str, tilt: float = 1, *, progress: float | None = None) -> str:
		"""Reference one static tilt or one normalized coordinate-motion sample."""
		if not isinstance(tilt, (int, float)) or isinstance(tilt, bool) or not math.isfinite(tilt):
			raise ValueError(f'Pose {pose_name} needs a finite tilt.')
		if not 0 <= tilt <= 1:
			raise ValueError(f'Pose {pose_name} tilt must be within [0, 1].')
		pose = replication_proteins.POSES[pose_name]
		if pose.motion is None:
			if progress is not None:
				raise ValueError(f'Static pose {pose_name} does not accept motion progress.')
			return self._static(pose_name, pose, tilt)
		if tilt != 1:
			raise ValueError(f'Motion pose {pose_name} requires the default tilt.')
		if not isinstance(progress, (int, float)) or isinstance(progress, bool):
			raise ValueError(f'Motion pose {pose_name} requires explicit finite progress.')
		if not math.isfinite(progress) or not 0 <= progress <= 1:
			raise ValueError(f'Motion pose {pose_name} progress must be within [0, 1].')
		return self._motion(pose_name, pose, round(progress, 6))

	def _static(self, pose_name: str, pose: replication_proteins.Pose, tilt: float) -> str:
		"""Return the cached native drawing for a static deposited pose."""
		key = pose_name, tilt
		if key not in self.drawings:
			name = pose_name if tilt == 1 else f'{pose_name}-{len(self.drawings)}'
			self._check_name(name)
			settings = self.output / f'{name}.json'
			drawing = enzyme(settings, self.binary, self._source(pose.code), tilt, pose)
			self.drawings[key] = name, drawing
			self.pose_files[name] = pose.code
			self.pose_sources[pose_name] = pose.code
		return self._reference(key)

	def _motion(self, pose_name: str, pose: replication_proteins.Pose, progress: float) -> str:
		"""Write and render one cached motion coordinate sample."""
		key = pose_name, progress
		if key not in self.drawings:
			if pose_name not in self.prepared_motions:
				start = self._source(pose.motion.start) if isinstance(pose.motion, motion.Pair) else None
				self.prepared_motions[pose_name] = motion.prepare(
					reference=self._source(pose.code), chains=pose.chains,
					motion=pose.motion, start=start)
			name = f'{pose_name}-{progress:.6f}'
			self._check_name(name)
			sample = self.output / f'{name}.cif'
			self.prepared_motions[pose_name].write(sample, progress)
			settings = self.output / f'{name}.json'
			drawing = enzyme(settings, self.binary, sample, 1, pose)
			self.drawings[key] = name, drawing
			self.pose_sources[pose_name] = pose.code
			self.motion_samples[name] = {'motion': pose_name, 'progress': progress,
				'filename': sample.name, 'sha256': native.sha256(sample), 'frames': []}
		name, _ = self.drawings[key]
		frames = self.motion_samples[name]['frames']
		if not frames or frames[-1] != self.frame_index:
			frames.append(self.frame_index)
		return self._reference(key)

	def _source(self, code: str) -> pathlib.Path:
		"""Resolve one motion endpoint and retain its source hash."""
		if code not in self.sources:
			source = structures.original(code)
			self.sources[code] = source
			self.source_hashes[code] = native.sha256(source)
		source = self.sources[code]
		return source

	def _check_name(self, name: str) -> None:
		"""Reserve a unique native definition and output stem."""
		if name in self.native_names:
			raise ValueError(f'Duplicate native pose name: {name}')
		self.native_names.add(name)

	def _reference(self, key: tuple[str, float]) -> str:
		"""Register a cached native definition and return its SVG reference."""
		name, drawing = self.drawings[key]
		self.current[name] = drawing
		art = f'<use xlink:href="#p{name}"/>'
		return art


Frame = collections.abc.Callable[[float, Protein], str]


def label(text: str, x: float, y: float, size: int, color: str) -> str:
	art = f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}"'
	art += f' stroke="white" stroke-width="6" paint-order="stroke">{text}</text>'
	return art


def document(body: str, title: str, description: str, definitions: str = '') -> str:
	"""Wrap an illustration in the fixed accessible classroom SVG canvas."""
	art = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
	art += f' width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" text-anchor="middle"'
	art += ' font-family="Atkinson Hyperlegible Next, sans-serif" font-weight="bold"'
	art += ' stroke-linejoin="round"><title>' + title + '</title><desc>' + description + '</desc>'
	art += '<defs>' + definitions + '</defs>' + body + '</svg>'
	return art


def caption(t: float, cues: list[tuple[float, str]], *, size: int = 38) -> str:
	"""Render the latest teaching cue in the fixed bottom-caption position."""
	text = next(text for start, text in reversed(cues) if t >= start)
	art = label(text, 640, 606, size, '#152d45')
	return art


def place(art: str, x: float, y: float, scale: float = 1, angle: float = 0,
	opacity: float = 1) -> str:
	"""Place one protein drawing without making each builder repeat SVG transforms."""
	placed = f'<g opacity="{opacity:.3f}" transform="translate({x:.3f} {y:.3f})'
	placed += f' rotate({angle:.3f}) scale({scale:.4f})">' + art + '</g>'
	return placed


@dataclasses.dataclass(frozen=True, kw_only=True)
class Chapter:
	"""Define a timed scene, its SVG metadata, and named stills in seconds."""

	scene: Frame
	seconds: int
	title: str
	description: str
	stills: tuple[tuple[float, str], ...]
	poster: str
	definitions: str = ''

	def frame(self, t: float, protein: Protein) -> str:
		"""Fade to transparent during the final second before restarting the scene."""
		end = self.seconds - REPLAY_SECONDS
		if t <= end:
			return self.scene(t, protein)
		center = end + REPLAY_SECONDS / 2
		opacity = ease(abs(t - center), 0, REPLAY_SECONDS / 2)
		moment = end if t < center else 0
		return f'<g opacity="{opacity:.3f}">' + self.scene(moment, protein) + '</g>'

	def _document(self, body: str) -> str:
		"""Apply the same SVG metadata and definitions to every format."""
		return document(body, self.title, self.description, self.definitions)

	def _still_frames(self, count: int) -> tuple[dict[int, str], int]:
		"""Resolve named times to frames before writing any render artifacts."""
		stills = {}
		names = set()
		pose_files = {pose + '.svg' for pose in replication_proteins.POSES}
		for time, name in self.stills:
			if not 0 <= time < self.seconds:
				raise ValueError('Editable still times must be inside the animation.')
			index = round(time * FPS)
			if index >= count:
				raise ValueError('Editable still times must resolve to an animation frame.')
			if index in stills:
				raise ValueError('Editable stills must select distinct frames.')
			if name in names:
				raise ValueError('Editable still names must be unique.')
			if pathlib.PurePath(name).name != name or pathlib.Path(name).suffix != '.svg':
				raise ValueError(f'Invalid editable still name: {name}')
			if name == 'animation.svg' or name in pose_files:
				raise ValueError(f'Editable still name is already reserved: {name}')
			stills[index] = name
			names.add(name)
		if self.poster not in names:
			raise ValueError('The poster must name an editable still.')
		poster = next(index for index, name in stills.items() if name == self.poster)
		if poster % _VECTOR_FRAME_STEP:
			raise ValueError('The poster must be a sampled vector frame.')
		return stills, poster

	def build(self, binary: pathlib.Path, output: pathlib.Path) -> None:
		"""Compose each frame once and reuse its poses for raster and vector delivery."""
		count = self.seconds * FPS
		stills, poster = self._still_frames(count)
		frames = output / 'frames'
		frames.mkdir(parents=True, exist_ok=True)
		renderer = native.sha256(binary)
		delivery.invalidate_render(output)
		samples = []
		vector = {}
		still_scenes = {}
		protein = Protein(binary, output)

		for index in range(count):
			protein.begin_frame(index)
			body = self.frame(index / FPS, protein)
			if index % _VECTOR_FRAME_STEP == 0:
				samples.append(body)
				vector.update(protein.current)
			scene = self._document('<defs>' + protein.definitions() + '</defs>' + body)
			if index in stills:
				still_scenes[stills[index]] = scene
			svg.render(scene, frames / f'frame_{index:03d}.png')
		if native.sha256(binary) != renderer:
			raise ValueError('The renderer changed during frame rendering.')
		protein.verify()
		collisions = set(still_scenes).intersection(f'{name}.svg' for name in protein.native_names)
		if collisions:
			raise ValueError(f'Editable still would overwrite a native pose: {sorted(collisions)[0]}')
		for name, scene in still_scenes.items():
			(output / name).write_text(scene)
		animation = svg.loop(list(vector.values()), samples, self.seconds, poster // _VECTOR_FRAME_STEP)
		(output / 'animation.svg').write_text(self._document(animation))
		delivery.prune_numbered_files(frames, count)
		delivery.encode(frames, count, FPS, poster_frame=poster)
		record = protein.record() | {'renderer': renderer, 'frames': count, 'fps': FPS,
			'size': [WIDTH, HEIGHT], 'preview_frame': poster,
			'editable_stills': {name: index for index, name in stills.items()}}
		delivery.publish_render(output, record)
