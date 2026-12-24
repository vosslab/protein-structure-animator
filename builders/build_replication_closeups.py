#!/usr/bin/env python3
"""Render a 40-second close-up reel from the replication structural motions."""

import json
import pathlib

import examples.replication.render as chapter_render
import protein_animator.cli
import protein_animator.motion as motion
import protein_animator.native as native
import protein_animator.replication as replication
import protein_animator.replication_proteins as replication_proteins
import protein_animator.svg as svg


OUT = native.ROOT / 'output' / 'replication' / 'closeups'
MOVIE = native.ROOT / 'output' / 'replication' / 'protein_motion.mp4'
FPS = replication.FPS
FRAMES_PER_SCENE = 5 * FPS
HOLD_FRAMES = FPS
MOVING_START = HOLD_FRAMES
MOVING_END = FRAMES_PER_SCENE - HOLD_FRAMES
FIT_WIDTH, FIT_HEIGHT = 560, 550


SCENES = (
	{
		'role': 'helicase_load', 'chapter': 'Origin opening', 'name': 'DnaB helicase',
		'cue': ('The gold ring closes beside', 'the coral DnaC loader.'),
		'states': ('open ring', 'closed ring'),
		'accent': '#a2590f',
		'reverse': False,
	},
	{
		'role': 'gyrase_gate', 'chapter': 'Fork relief', 'name': 'DNA gyrase',
		'cue': ('The two halves swing apart', 'to open the DNA gate.'),
		'states': ('closed gate', 'open gate'),
		'accent': '#673883', 'reverse': False,
	},
	{
		'role': 'ssb', 'chapter': 'Strand protection', 'name': 'SSB tetramer',
		'cue': ('Watch the outer loops shift', 'as single-stranded DNA binds.'),
		'states': ('DNA-free', 'DNA-bound'),
		'accent': '#357f2b',
		'reverse': False,
	},
	{
		'role': 'clamp_load', 'chapter': 'Clamp loading', 'name': 'Beta clamp',
		'cue': ('The orange ring closes', 'above the blue loader.'),
		'states': ('open clamp', 'closed clamp'),
		'accent': '#a84c0b',
		'reverse': False,
	},
	{
		'role': 'pol3_cycle', 'chapter': 'Lagging-strand cycle', 'name': 'DNA polymerase III',
		'cue': ('The teal tau fragment swings', 'toward the orange clamp.'),
		'states': ('DNA-free', 'DNA-bound'),
		'accent': '#04746b',
		'reverse': False,
	},
	{
		'role': 'pol1_cycle', 'chapter': 'Primer replacement', 'name': 'DNA polymerase I',
		'cue': ('Watch the gold loop move', 'as the enzyme closes.'),
		'states': ('open', 'closed'),
		'accent': '#a26711',
		'reverse': True,
	},
	{
		'role': 'topo4_gate', 'chapter': 'Chromosome separation', 'name': 'Topoisomerase IV',
		'cue': ('The purple halves open', 'for a second DNA duplex.'),
		'states': ('closed gate', 'open gate'),
		'accent': '#5134a1', 'reverse': False,
	},
	{
		'role': 'top1', 'chapter': 'Nick and relax', 'name': 'Human Top1',
		'cue': ('The light cap closes while', 'the catalytic side stays still.'),
		'states': ('open cap', 'closed cap'),
		'accent': '#704793', 'reverse': True,
	},
)


#============================================
def progress_at(frame: int, reverse: bool) -> tuple[float, float]:
	"""Return display and native motion progress for one five-second scene frame."""
	if not 0 <= frame < FRAMES_PER_SCENE:
		raise ValueError(f'Frame is outside its scene: {frame}')
	display = replication.ease(frame, MOVING_START, MOVING_END)
	native_progress = 1 - display if reverse else display
	return display, native_progress


#============================================
def view_box(path: pathlib.Path) -> tuple[float, float, float, float]:
	"""Read one native SVG viewport without changing its original coordinates."""
	text = path.read_text()
	prefix = 'viewBox="'
	start = text.index(prefix) + len(prefix)
	end = text.index('"', start)
	values = tuple(float(value) for value in text[start:end].split())
	if len(values) != 4 or values[2] <= 0 or values[3] <= 0:
		raise ValueError(f'Invalid viewBox in {path}')
	return values


#============================================
def union_box(paths: list[pathlib.Path]) -> tuple[float, float, float, float]:
	"""Return the fixed native viewport enclosing every sample of one motion."""
	boxes = [view_box(path) for path in paths]
	left = min(box[0] for box in boxes)
	top = min(box[1] for box in boxes)
	right = max(box[0] + box[2] for box in boxes)
	bottom = max(box[1] + box[3] for box in boxes)
	return left, top, right - left, bottom - top


#============================================
def placement(box: tuple[float, float, float, float], viewport: int) -> tuple[float, float, float]:
	"""Center one union crop in the left proof area after Protein's origin shift."""
	left, top, width, height = box
	scale = min(FIT_WIDTH / width, FIT_HEIGHT / height)
	center_x = left + width / 2 - viewport / 2
	center_y = top + height / 2 - viewport / 2
	return 325 - scale * center_x, 320 - scale * center_y, scale


#============================================
def evidence(scene: dict) -> str:
	"""Describe the actual deposited endpoints or authored hinge for one pose."""
	pose = replication_proteins.POSES[scene['role']]
	if isinstance(pose.motion, motion.Pair):
		start, end = pose.motion.start, pose.code
		if scene['reverse']:
			start, end = end, start
		return f'PDB {start} &#8594; {end}   |   Interpolation'
	if isinstance(pose.motion, motion.Hinge):
		return f'PDB {pose.code}   |   Illustrated hinge'
	raise ValueError(f"Close-up role has no motion: {scene['role']}")


#============================================
def prepare(protein: replication.Protein) -> tuple[
	dict[str, tuple[float, float, float]], list[dict]]:
	"""Request every production frame once, then measure each fixed proof crop."""
	places = {}
	frames = []
	for scene_index, scene in enumerate(SCENES):
		for frame in range(FRAMES_PER_SCENE):
			display, native_progress = progress_at(frame, scene['reverse'])
			protein.begin_frame(scene_index * FRAMES_PER_SCENE + frame)
			art = protein(scene['role'], progress=native_progress)
			frames.append({'scene': scene, 'display': display, 'art': art,
				'definitions': protein.definitions()})
		samples = [sample for sample in protein.record()['motion_samples'].values()
			if sample['motion'] == scene['role']]
		if len(samples) != MOVING_END - MOVING_START + 1:
			raise ValueError(f"Motion samples must be distinct: {scene['role']}")
		paths = [OUT / sample['filename'] for sample in samples]
		paths = [path.with_suffix('.svg') for path in paths]
		pose = replication_proteins.POSES[scene['role']]
		places[scene['role']] = placement(union_box(paths), pose.viewport_size)
	return places, frames


#============================================
def annotations(scene: dict, scene_index: int, display_progress: float) -> str:
	"""Draw the fixed teaching cue and the left-to-right state indicator."""
	end = 660 + 510 * display_progress
	art = '<g text-anchor="start">'
	phase = f'{scene_index + 1:02d}   {scene["chapter"].upper()}'
	art += f'<text x="660" y="125" font-size="25" fill="{scene["accent"]}">{phase}</text>'
	art += f'<text x="660" y="205" font-size="48" fill="#152d45">{scene["name"]}</text>'
	art += f'<text x="660" y="282" font-size="30" fill="#152d45">{scene["cue"][0]}</text>'
	art += f'<text x="660" y="320" font-size="30" fill="#152d45">{scene["cue"][1]}</text>'
	art += f'<text x="660" y="393" font-size="24" fill="#536d82">{scene["states"][0]}</text>'
	art += '<text x="1170" y="393" font-size="24" fill="#536d82" text-anchor="end">'
	art += scene['states'][1] + '</text>'
	art += '<path d="M660 421H1170" fill="none" stroke="#b8c6d0" stroke-width="10"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="M660 421H{end:.1f}" fill="none" stroke="{scene["accent"]}"'
	art += ' stroke-width="10" stroke-linecap="round"/>'
	art += f'<circle cx="{end:.1f}" cy="421" r="10" fill="{scene["accent"]}"/>'
	art += f'<text x="660" y="520" font-size="24" fill="#536d82">{evidence(scene)}</text>'
	return art + '</g>'


#============================================
def scene_document(scene: dict, scene_index: int, art: str, definitions: str,
	display_progress: float, place: tuple[float, float, float]) -> str:
	"""Compose one native protein sample with its explicit structural interpretation."""
	x, y, scale = place
	body = replication.place(art, x, y, scale)
	body += annotations(scene, scene_index, display_progress)
	description = evidence(scene).replace('&#8594;', 'to').replace('   |   ', '. ')
	return replication.document(body, scene['name'] + ' structural close-up', description, definitions)


#============================================
def render_frames(places: dict[str, tuple[float, float, float]], prepared: list[dict]) -> None:
	"""Rasterize all eight uninterrupted five-second close-ups at native frame rate."""
	frames = OUT / 'frames'
	frames.mkdir(parents=True, exist_ok=True)
	for frame_number, item in enumerate(prepared):
		scene_index = frame_number // FRAMES_PER_SCENE
		document = scene_document(item['scene'], scene_index, item['art'], item['definitions'],
			item['display'], places[item['scene']['role']])
		svg.render(document, frames / f'frame_{frame_number:04d}.png')


#============================================
def file_hashes(paths: list[pathlib.Path]) -> dict[str, str]:
	"""Record exact delivery and native-artifact bytes for a fresh-process check."""
	return {path.relative_to(OUT).as_posix(): native.sha256(path) for path in paths}


#============================================
def render(binary: pathlib.Path) -> None:
	"""Build the optional local close-up movie and its editable structural evidence."""
	OUT.mkdir(parents=True, exist_ok=True)
	renderer = native.sha256(binary)
	protein = replication.Protein(binary, OUT)
	places, prepared = prepare(protein)
	render_frames(places, prepared)
	frame_count = len(prepared)
	if native.sha256(binary) != renderer:
		raise ValueError('The renderer changed during frame rendering.')
	protein.verify()
	schedule = [
		(scene['role'], scene['chapter'], index * FRAMES_PER_SCENE, FRAMES_PER_SCENE)
		for index, scene in enumerate(SCENES)
	]
	metadata = OUT / 'chapters.ffmeta'
	metadata.write_text(chapter_render.chapter_metadata(schedule, FPS))
	MOVIE.parent.mkdir(parents=True, exist_ok=True)
	chapter_render.encode_continuous(OUT / 'frames', frame_count, FPS,
		chapter_render.chapter_starts(schedule, FPS), metadata, MOVIE)
	native_files = []
	for sample in protein.record()['motion_samples'].values():
		cif = OUT / sample['filename']
		native_files.extend((cif, cif.with_suffix('.json'), cif.with_suffix('.svg')))
	frame_files = [OUT / 'frames' / f'frame_{index:04d}.png' for index in range(frame_count)]
	if not all(path.is_file() for path in frame_files):
		raise ValueError('Close-up frame rendering did not produce the complete sequence.')
	record = protein.record() | {
		'renderer': renderer,
		'frames': frame_count,
		'fps': FPS,
		'preview_frame': FRAMES_PER_SCENE // 2,
		'size': [replication.WIDTH, replication.HEIGHT],
		'scenes': SCENES,
		'chapter_starts': chapter_render.chapter_starts(schedule, FPS),
		'union_placements': places,
		'native_files': file_hashes(native_files),
		'frame_files': file_hashes(frame_files),
		'metadata_sha256': native.sha256(metadata),
		'movie_sha256': native.sha256(MOVIE),
	}
	(OUT / 'render.json').write_text(json.dumps(record, indent=2) + '\n')


if __name__ == '__main__':
	render(protein_animator.cli.renderer(__doc__))
