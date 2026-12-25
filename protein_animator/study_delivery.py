"""Render registered molecular poses and their classroom comparisons."""

# Standard library
import math
import pathlib
import dataclasses
import collections

# Third-party modules
import PIL.Image

# Local modules
import protein_animator.study as study
import protein_animator.native as native
import protein_animator.delivery as delivery
import protein_animator.study_art as study_art
import protein_animator.study_projection as study_projection

FPS = 20
COUNT = 15 * FPS
EXPOSURE_STEPS = 12
IMAGE_MAX_SIDE = 800


@dataclasses.dataclass(frozen=True)
class _Frame:
	"""The authored pose and its presentation at one frame."""

	state: study.State
	position: float
	exposure: float = 0.0
	question: bool = False


@dataclasses.dataclass(frozen=True)
class _Phase:
	"""A contiguous question, explanation, crossing or comparison."""

	kind: str
	frames: tuple[_Frame, ...]


#============================================
def _ease(progress: float) -> float:
	return (1 - math.cos(math.pi * progress)) / 2


#============================================
def _hold(state: study.State, position: float, count: int, *, fade_out: bool = False) -> _Phase:
	steps = [min(index, EXPOSURE_STEPS) for index in range(count)]
	if fade_out:
		steps = [min(step, count - 1 - index) for index, step in enumerate(steps)]
	has_focus = bool(state.main.wash or state.inset.wash)
	frames = tuple(_Frame(state, position, _ease(step / EXPOSURE_STEPS) if has_focus else 0.0)
		for step in steps)
	return _Phase('explanation', frames)


#============================================
def _timeline(lesson: study.Study) -> tuple[_Phase, ...]:
	"""Plan a prediction, the forward comparison and an exact return to the question."""
	if len(lesson.states) not in (2, 3) or (lesson.interpolate is not None and len(lesson.states) != 2):
		raise ValueError('A study needs two or three authored poses, or two with interpolation')
	first, second = lesson.states[:2]
	opening = _Frame(first, 0.0, question=True)
	phases = [_Phase('question', (opening,) * 70)]
	interpolate = lesson.interpolate
	if interpolate is not None:
		crossing = []
		for index in range(1, 61):
			progress = _ease(index / 61)
			crossing.append(_Frame(interpolate(progress), progress))
		phases.extend((_hold(first, 0.0, 60, fade_out=True), _Phase('interpolation', tuple(crossing)),
			_hold(second, 1.0, 90)))
	elif len(lesson.states) == 2:
		phases.extend((_hold(first, 0.0, 70), _hold(second, 1.0, 80)))
		for position, state in enumerate(lesson.states):
			replay = dataclasses.replace(state, source=f'Replay \u00b7 {state.source}')
			phases.append(_Phase('comparison replay', (_Frame(replay, float(position), 1.0),) * 30))
	else:
		phases.extend(_hold(state, index / 2, 70) for index, state in enumerate(lesson.states))
	phases.append(_Phase('return to question', (opening,) * 20))
	return tuple(phases)


class _PanelDelivery:
	"""Render each panel once with its common camera and retain reused layers."""

	def __init__(self, panels: list[study.Panel], angles: tuple[float, float, float],
		size: tuple[int, int], scenes: pathlib.Path, name: str) -> None:
		unique = list(dict.fromkeys(panels))
		self.camera = study_projection.fit(unique, angles, size)
		self.stems = {panel: scenes / f'{name}_{index:03d}' for index, panel in enumerate(unique)}
		self.remaining = collections.Counter(panels)
		self.layers = {}
		self.digests = {}

	#============================================
	def draw(self, binary: pathlib.Path, panel: study.Panel, exposure: float) -> PIL.Image.Image:
		stem = self.stems[panel]
		if panel in self.layers:
			base, focus = self.layers[panel]
		else:
			base, focus = self.camera.render(binary, panel, stem)
			self.digests[panel] = native.sha256(stem.with_suffix('.cif'))
			if self.remaining[panel] > 1:
				self.layers[panel] = base, focus
		self.remaining[panel] -= 1
		if self.remaining[panel] == 0:
			self.layers.pop(panel, None)
		if focus is None or not panel.wash or not exposure:
			return base
		amount = panel.wash * exposure
		return PIL.Image.blend(base.convert('RGBa'), focus.convert('RGBa'), amount).convert('RGBA')

	#============================================
	def record(self, panel: study.Panel) -> dict:
		return {'scene': f'scenes/{self.stems[panel].name}',
			'deposit': panel.atoms.source.name, 'selected_atoms': len(panel.atoms.atoms),
			'derived_cif_sha256': self.digests[panel], 'focus_wash': panel.wash}


#============================================
def _sources(panels: list[study.Panel]) -> dict[pathlib.Path, str]:
	"""Confirm that every selection came from the current, preserved deposit."""
	sources = {}
	for panel in panels:
		atoms = panel.atoms
		if atoms.source not in sources:
			sources[atoms.source] = native.sha256(atoms.source)
		if atoms.digest != sources[atoms.source]:
			raise ValueError(f'Source changed after pose preparation: {atoms.source}')
	return sources


class _StudyFrames:
	"""Combine the two native panels on a fixed classroom canvas."""

	def __init__(self, lesson: study.Study, phases: tuple[_Phase, ...], scenes: pathlib.Path) -> None:
		self.lesson = lesson
		self.frames = [frame for phase in phases for frame in phase.frames]
		if len(self.frames) != COUNT:
			raise ValueError(f'Study timeline needs {COUNT} frames, found {len(self.frames)}')
		unique = list(dict.fromkeys(self.frames))
		main_panels = [frame.state.main for frame in unique]
		inset_panels = [frame.state.inset for frame in unique]
		self.sources = _sources(main_panels + inset_panels)
		self.main = _PanelDelivery(main_panels, lesson.angles, study_art.MAIN_SIZE, scenes, 'main')
		inset_angles = lesson.inset_angles if lesson.inset_angles is not None else lesson.angles
		self.inset = _PanelDelivery(inset_panels, inset_angles, study_art.INSET_SIZE, scenes, 'inset')

	#============================================
	def draw(self, binary: pathlib.Path, frame: _Frame) -> PIL.Image.Image:
		state = frame.state
		main = self.main.draw(binary, state.main, frame.exposure)
		inset = self.inset.draw(binary, state.inset, frame.exposure)
		return study_art.compose(self.lesson, state, main, inset, self.main.camera, self.inset.camera,
			question=frame.question, position=frame.position)

	#============================================
	def record(self, phases: tuple[_Phase, ...]) -> dict:
		poses = {state: index for index, state in
			enumerate(dict.fromkeys(frame.state for frame in self.frames))}
		pose_records = [{'pose': index, 'name': state.name, 'source': state.source,
			'caption': state.caption, 'detail': state.detail, 'main': self.main.record(state.main),
			'inset': self.inset.record(state.inset)} for state, index in poses.items()]
		chapters = delivery.chapter_schedule([(phase.kind, len(phase.frames)) for phase in phases])
		phase_records = []
		for phase, chapter in zip(phases, chapters, strict=True):
			start = chapter.start
			jump = start + EXPOSURE_STEPS if phase.kind == 'explanation' else start
			phase_records.append({'kind': chapter.title, 'start_frame': start, 'end_frame': chapter.end,
				'start_seconds': start / FPS, 'end_seconds': chapter.end / FPS,
				'jump_frame': jump, 'jump_seconds': jump / FPS,
				'first_pose': poses[phase.frames[0].state], 'last_pose': poses[phase.frames[-1].state]})
		return {'phases': phase_records, 'poses': pose_records,
			'frame_poses': [poses[frame.state] for frame in self.frames],
			'cameras': {'main': self.main.camera.record(), 'inset': self.inset.camera.record()}}


#============================================
def render(binary: pathlib.Path, lesson: study.Study) -> None:
	"""Render and encode an authored fixed-camera study."""
	output = native.ROOT / 'output' / 'molecular_motions' / lesson.slug
	frames = output / 'frames'
	scenes = output / 'scenes'
	phases = _timeline(lesson)
	studio = _StudyFrames(lesson, phases, scenes)
	renderer_hash = native.sha256(binary)
	# The parent completion record includes this lesson's managed output.
	delivery.invalidate_render(output.parent)
	delivery.invalidate_render(output)
	frames.mkdir(parents=True, exist_ok=True)
	saved = {}
	for index, frame in enumerate(studio.frames):
		path = frames / f'frame_{index:03d}.png'
		# Rebuild paths safely even when they are linked to a previous run's held frames.
		path.unlink(missing_ok=True)
		if frame in saved:
			path.hardlink_to(saved[frame])
		else:
			studio.draw(binary, frame).save(path)
			saved[frame] = path
	for source, digest in studio.sources.items():
		if native.sha256(source) != digest:
			raise ValueError(f'Source changed during rendering: {source}')
	if native.sha256(binary) != renderer_hash:
		raise ValueError(f'Renderer changed during rendering: {binary}')
	delivery.prune_numbered_files(frames, COUNT)
	record = studio.record(phases)
	poster = max(phase['jump_frame'] for phase in record['phases'] if phase['kind'] == 'explanation')
	with PIL.Image.open(frames / f'frame_{poster:03d}.png') as image:
		size = image.size
		if image.mode != 'RGBA' or image.getchannel('A').getextrema()[0] == 255:
			raise ValueError('The study poster needs a transparent canvas')
	delivery.encode(frames, COUNT, FPS, poster_frame=poster, image_max_side=IMAGE_MAX_SIDE)
	focus_suffixes = ('.focus.json', '.focus.bounds.json', '.focus.png')
	for name, panels in (('main', studio.main), ('inset', studio.inset)):
		for suffix in ('.cif', '.json', '.bounds.json', '.png', *focus_suffixes):
			delivery.prune_numbered_files(scenes, len(panels.stems), stems=(name,), suffix=suffix)
		for panel, stem in panels.stems.items():
			if panel.focus is None:
				for suffix in focus_suffixes:
					stem.with_suffix(suffix).unlink(missing_ok=True)
	delivery.publish_render(output, {
		'slug': lesson.slug, 'title': lesson.title, 'question': lesson.question,
		'detail_title': lesson.detail_title, 'evidence': lesson.evidence,
		'motion_class': 'endpoint interpolation' if lesson.interpolate is not None
		else 'registered experimental poses',
		'deposits': {source.name: digest for source, digest in studio.sources.items()},
		'renderer': renderer_hash, 'renderer_path': str(binary.resolve()),
		'frames': COUNT, 'fps': FPS, 'duration_seconds': COUNT / FPS,
		'size': size, 'alpha': True, 'poster_frame': poster, 'image_max_side': IMAGE_MAX_SIDE, **record,
	})
