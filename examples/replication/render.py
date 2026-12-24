#!/usr/bin/env python3
"""Render seven bacterial DNA replication chapters and a human Top1 companion."""

import json
import pathlib
import subprocess
import sys
import tempfile

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as replication

CLIPS = (
	('origin', 'Opening the replication origin'),
	('fork', 'Opening a DNA replication fork'),
	('priming', 'Protecting strands and making primers'),
	('leading', 'Loading a clamp and extending the leading strand'),
	('lagging', 'Making Okazaki fragments'),
	('maturation', 'Replacing primers and sealing nicks'),
	('termination', 'Converging forks and separating chromosomes'),
)

COMPANIONS = (
	('top1', 'Human Top1 nick-and-relaxation comparison'),
)

ANIMATIONS = CLIPS + COMPANIONS


#============================================
def output_directory(name: str) -> pathlib.Path:
	"""Return the one stable delivery folder for a named chapter."""
	directory = native.ROOT / 'output' / f'replication_{name}'
	return directory


#============================================
def record(name: str) -> dict:
	"""Read one completed builder record and reject an incomplete delivery."""
	directory = output_directory(name)
	record_path = directory / 'render.json'
	if not record_path.is_file():
		raise ValueError(f'Missing render record: {record_path}')
	result = json.loads(record_path.read_text())
	if not isinstance(result['frames'], int) or not isinstance(result['fps'], int):
		raise ValueError(f'Invalid frame timing: {record_path}')
	if result['frames'] < 1 or result['fps'] < 1:
		raise ValueError(f'Non-positive frame timing: {record_path}')
	frames = directory / 'frames'
	expected = [frames / f'frame_{index:03d}.png' for index in range(result['frames'])]
	if sorted(frames.glob('frame_*.png')) != expected:
		raise ValueError(f'Frame sequence does not match {record_path}')
	return result


#============================================
def chapter_schedule(records: list[dict]) -> list[tuple[str, str, int, int]]:
	"""Return each named chapter's start frame and length from its render record."""
	position = 0
	schedule = []
	for (name, title), clip_record in zip(CLIPS, records, strict=True):
		count = clip_record['frames']
		schedule.append((name, title, position, count))
		position += count
	return schedule


#============================================
def chapter_metadata(schedule: list[tuple[str, str, int, int]], fps: int) -> str:
	"""Describe the exact chapter schedule for the movie container."""
	lines = [';FFMETADATA1']
	for _, title, start, count in schedule:
		start_ms = start * 1000 // fps
		end_ms = (start + count) * 1000 // fps
		if start_ms * fps != start * 1000 or end_ms * fps != (start + count) * 1000:
			raise ValueError('Replication chapters require whole-millisecond frame timing.')
		lines += ['[CHAPTER]', 'TIMEBASE=1/1000', f'START={start_ms}',
			f'END={end_ms}', 'title=' + title]
	metadata = '\n'.join(lines) + '\n'
	return metadata


#============================================
def chapter_starts(schedule: list[tuple[str, str, int, int]], fps: int) -> list[float]:
	"""Return the chapter schedule as exact seek points in seconds."""
	starts = [start / fps for _, _, start, _ in schedule]
	return starts


#============================================
def continuous_frames(schedule: list[tuple[str, str, int, int]], fps: int,
	target: pathlib.Path) -> int:
	"""Link all source frames into one uninterrupted numbered PNG sequence."""
	replay_frames = replication.REPLAY_SECONDS * fps
	if replay_frames != int(replay_frames):
		raise ValueError('Replay duration must contain a whole number of frames.')
	replay_frames = int(replay_frames)
	for name, _, start, count in schedule:
		if count <= replay_frames:
			raise ValueError(f'Replication chapter is shorter than its replay seam: {name}')
		frames = output_directory(name) / 'frames'
		for index in range(count):
			# Standalone loops fade and restart. The linear film holds the completed scene.
			source_index = min(index, count - replay_frames)
			source = frames / f'frame_{source_index:03d}.png'
			link = target / f'frame_{start + index:04d}.png'
			link.symlink_to(source.resolve())
	_, _, start, count = schedule[-1]
	total = start + count
	return total


#============================================
def encode_continuous(frames: pathlib.Path, count: int, fps: int, starts: list[float],
	metadata: pathlib.Path, target: pathlib.Path) -> None:
	"""Encode transparent source frames over white as a chaptered classroom MP4."""
	width, height = replication.WIDTH, replication.HEIGHT
	force_keyframes = ','.join(f'{start:.3f}' for start in starts)
	command = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(fps),
		'-i', str(frames / 'frame_%04d.png'), '-f', 'lavfi', '-i',
		f'color=c=white:s={width}x{height}:r={fps}', '-i', str(metadata),
		'-filter_complex', '[1:v][0:v]overlay=shortest=1:format=auto[movie]', '-map', '[movie]',
		'-map_metadata', '2', '-map_chapters', '2', '-frames:v', str(count),
		'-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
		'-force_key_frames', force_keyframes, '-movflags', '+faststart', str(target)]
	subprocess.run(command, check=True)


#============================================
def combine() -> pathlib.Path:
	"""Encode one chaptered movie that preserves each completed process state."""
	records = [record(name) for name, _ in CLIPS]
	fps = {clip_record['fps'] for clip_record in records}
	if fps != {replication.FPS}:
		raise ValueError(f'Replication chapters must share {replication.FPS} fps: {sorted(fps)}')
	schedule = chapter_schedule(records)
	output = native.ROOT / 'output' / 'replication'
	output.mkdir(parents=True, exist_ok=True)
	target = output / 'replication.mp4'
	with tempfile.TemporaryDirectory(prefix='replication_', dir=output) as temporary:
		work = pathlib.Path(temporary)
		metadata = work / 'chapters.ffmeta'
		metadata.write_text(chapter_metadata(schedule, replication.FPS))
		frames = work / 'frames'
		frames.mkdir()
		count = continuous_frames(schedule, replication.FPS, frames)
		encode_continuous(frames, count, replication.FPS,
			chapter_starts(schedule, replication.FPS), metadata, target)
	return target


#============================================
def render(binary: pathlib.Path) -> pathlib.Path:
	"""Run every chapter from a fresh process before combining its delivery media."""
	for name, _ in ANIMATIONS:
		builder = native.ROOT / 'builders' / f'build_replication_{name}.py'
		if not builder.is_file():
			raise ValueError(f'Missing replication chapter builder: {builder}')
		command = [sys.executable, str(builder), '--illustrate', str(binary)]
		subprocess.run(command, check=True)
	target = combine()
	return target


#============================================
def main() -> None:
	"""Parse the native renderer path and build the complete teaching sequence."""
	binary = protein_animator.cli.renderer(__doc__)
	target = render(binary)
	print(target)


if __name__ == '__main__':
	main()
