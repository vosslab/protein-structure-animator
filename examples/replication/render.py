#!/usr/bin/env python3
"""Render seven bacterial DNA replication chapters and a human Top1 companion."""

# Standard Library
import sys
import json
import pathlib
import tempfile
import subprocess

# Local repo modules
import protein_animator.cli
import protein_animator.native as native
import protein_animator.delivery as delivery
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
def continuous_frames(schedule: list[delivery.Chapter], fps: int, target: pathlib.Path) -> None:
	"""Link all source frames into one uninterrupted numbered PNG sequence."""
	replay_frames = replication.REPLAY_SECONDS * fps
	if replay_frames != int(replay_frames):
		raise ValueError('Replay duration must contain a whole number of frames.')
	replay_frames = int(replay_frames)
	for (name, _), chapter in zip(CLIPS, schedule, strict=True):
		count = chapter.end - chapter.start
		if count <= replay_frames:
			raise ValueError(f'Replication chapter is shorter than its replay seam: {name}')
		frames = output_directory(name) / 'frames'
		for index in range(count):
			# Standalone loops fade and restart. The linear film holds the completed scene.
			source_index = min(index, count - replay_frames)
			source = frames / f'frame_{source_index:03d}.png'
			link = target / f'frame_{chapter.start + index:04d}.png'
			link.symlink_to(source.resolve())


#============================================
def combine() -> pathlib.Path:
	"""Encode one chaptered movie that preserves each completed process state."""
	records = {name: record(name) for name, _ in CLIPS}
	formats = {(item['fps'], *item['size']) for item in records.values()}
	if len(formats) != 1:
		raise ValueError(f'Replication chapters must share a frame rate and canvas: {sorted(formats)}')
	fps, width, height = formats.pop()
	schedule = delivery.chapter_schedule([(title, records[name]['frames']) for name, title in CLIPS])
	output = native.ROOT / 'output' / 'replication'
	output.mkdir(parents=True, exist_ok=True)
	target = output / 'replication.mp4'
	with tempfile.TemporaryDirectory(prefix='replication_', dir=output) as temporary:
		work = pathlib.Path(temporary)
		frames = work / 'frames'
		frames.mkdir()
		continuous_frames(schedule, fps, frames)
		delivery.encode_chaptered(frames, schedule, fps, (width, height), work / 'chapters.ffmeta',
			target)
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
