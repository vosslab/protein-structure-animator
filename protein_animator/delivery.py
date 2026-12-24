"""Manage completion records and encode rendered PNG sequences."""

# Standard Library
import re
import sys
import json
import pathlib
import subprocess
import dataclasses

# Local repo modules
import protein_animator.native as native


@dataclasses.dataclass(frozen=True)
class Chapter:
	"""A titled interval with an inclusive start and exclusive end frame."""

	title: str
	start: int
	end: int


#============================================
def invalidate_render(output: pathlib.Path) -> None:
	"""Withdraw the completion record before replacing render outputs."""
	(output / 'render.json').unlink(missing_ok=True)


#============================================
def publish_render(output: pathlib.Path, record: dict) -> None:
	"""Publish the completion record atomically after validation and encoding."""
	manifest = output / 'render.json'
	temporary = manifest.with_suffix('.json.tmp')
	temporary.write_text(json.dumps(record, indent=2) + '\n', encoding='utf-8')
	temporary.replace(manifest)


#============================================
def prune_numbered_files(directory: pathlib.Path, count: int, *, digits: int = 3,
	stems: tuple[str, ...] = ('frame',), suffix: str = '.png') -> None:
	"""Remove surplus files in the specified generated series after rendering."""
	stems_pattern = '|'.join(re.escape(stem) for stem in stems)
	# Match the minimum-width zero padding used by the writers.
	indices = rf'([0-9]{{{digits}}}|[1-9][0-9]{{{digits},}})'
	pattern = re.compile(rf'(?:{stems_pattern})_{indices}{re.escape(suffix)}')
	for path in directory.iterdir():
		match = pattern.fullmatch(path.name)
		if match is not None and int(match[1]) >= count and path.is_file():
			path.unlink()


#============================================
def command(frames: pathlib.Path, count: int) -> list[str]:
	return [sys.executable, str(native.ROOT / 'tools/encode_loop.py'), str(frames),
		'--count', str(count)]


#============================================
def check_frames(frames: pathlib.Path, count: int) -> tuple[int, int]:
	output = subprocess.check_output(command(frames, count) + ['--check-only'], text=True)
	width, height = output.split()
	return int(width), int(height)


#============================================
def encode(frames: pathlib.Path, count: int, fps: int, *, poster_frame: int = 0,
	image_max_side: int | None = None, output_stem: pathlib.Path | None = None) -> None:
	"""Encode media with an optional destination stem and animated image size limit."""
	if not 0 <= poster_frame < count:
		raise ValueError(f'poster_frame must be from 0 through {count - 1}')
	command_line = command(frames, count) + ['--fps', str(fps), '--poster-frame',
		str(poster_frame)]
	if image_max_side is not None:
		command_line += ['--image-max-side', str(image_max_side)]
	if output_stem is not None:
		command_line += ['--output-stem', str(output_stem)]
	subprocess.run(command_line, check=True)


#============================================
def chapter_schedule(chapters: list[tuple[str, int]]) -> list[Chapter]:
	"""Assign consecutive frame intervals from ordered titles and lengths."""
	if not chapters:
		raise ValueError('A chaptered film needs at least one chapter.')
	position = 0
	schedule = []
	for title, count in chapters:
		if count < 1:
			raise ValueError(f'Chapter needs at least one frame: {title}')
		end = position + count
		schedule.append(Chapter(title, position, end))
		position = end
	return schedule


#============================================
def _chapter_metadata(schedule: list[Chapter], fps: int) -> str:
	"""Write chapter boundaries in frame ticks and escape FFmetadata titles."""
	escape = str.maketrans({character: '\\' + character for character in '\\=;#\n'})
	lines = [';FFMETADATA1']
	for chapter in schedule:
		lines += ['[CHAPTER]', f'TIMEBASE=1/{fps}', f'START={chapter.start}',
			f'END={chapter.end}', 'title=' + chapter.title.translate(escape)]
	metadata = '\n'.join(lines) + '\n'
	return metadata


#============================================
def encode_chaptered(frames: pathlib.Path, schedule: list[Chapter], fps: int,
	size: tuple[int, int], metadata: pathlib.Path, target: pathlib.Path) -> list[float]:
	"""Encode frames starting at frame_0000.png and return chapter starts in seconds."""
	width, height = size
	metadata.write_text(_chapter_metadata(schedule, fps), encoding='utf-8')
	keyframes = '+'.join(f'eq(n,{chapter.start})' for chapter in schedule)
	command_line = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(fps),
		'-start_number', '0', '-i', str(frames / 'frame_%04d.png'), '-f', 'lavfi', '-i',
		f'color=c=white:s={width}x{height}:r={fps}', '-i', str(metadata),
		'-filter_complex', '[1:v][0:v]overlay=shortest=1:format=auto[movie]', '-map', '[movie]',
		'-map_metadata', '2', '-map_chapters', '2', '-frames:v', str(schedule[-1].end),
		'-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
		'-force_key_frames', f'expr:{keyframes}', '-movflags', '+faststart', str(target)]
	subprocess.run(command_line, check=True)
	starts = [chapter.start / fps for chapter in schedule]
	return starts
