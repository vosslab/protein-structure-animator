#!/usr/bin/env python3
"""Build the molecular motion studies and assemble their chaptered movie."""

# Standard library
import sys
import json
import hashlib
import pathlib
import argparse
import tempfile
import subprocess

# Local modules
import builders.motion_catalog as motion_catalog
import protein_animator.native as native
import protein_animator.delivery as delivery
import protein_animator.study_delivery as study_delivery

OUTPUT = native.ROOT / 'output' / 'molecular_motions'
SIZE = (1600, 900)
FPS = study_delivery.FPS
COUNT = study_delivery.COUNT


#============================================
def _check_pose_timing(record: dict, path: pathlib.Path) -> None:
	"""Check that every source frame has a pose and belongs to one timed phase."""
	frame_poses = record['frame_poses']
	pose_ids = {pose['pose'] for pose in record['poses']}
	if len(frame_poses) != COUNT or not set(frame_poses) <= pose_ids:
		raise ValueError(f'Frame poses do not match the recorded poses in {path}')
	start = 0
	for phase in record['phases']:
		end = phase['end_frame']
		jump = phase['jump_frame']
		if phase['start_frame'] != start or not start <= jump < end <= COUNT:
			raise ValueError(f'Invalid phase boundaries in {path}')
		if (phase['start_seconds'], phase['jump_seconds'], phase['end_seconds']) != (
			start / FPS, jump / FPS, end / FPS):
			raise ValueError(f'Phase times do not match frame boundaries in {path}')
		if (phase['first_pose'], phase['last_pose']) != (frame_poses[start], frame_poses[end - 1]):
			raise ValueError(f'Phase poses do not match the frame sequence in {path}')
		start = end
	if start != COUNT:
		raise ValueError(f'Recorded phases do not cover all {COUNT} frames in {path}')


#============================================
def _completed_study(directory: pathlib.Path) -> tuple[str, str, int]:
	"""Return the chapter title, receipt digest and final explanatory frame index."""
	path = directory / 'render.json'
	if not path.is_file():
		raise ValueError(f'Missing completed study record: {path}')
	contents = path.read_bytes()
	record = json.loads(contents)
	if (record['slug'], record['frames'], record['fps'], record['duration_seconds']) != (
		directory.name, COUNT, FPS, COUNT / FPS):
		raise ValueError(f'Study identity or frame timing disagrees with the series format: {path}')
	title = record['title']
	if not isinstance(title, str) or not title.strip():
		raise ValueError(f'Missing chapter title in {path}')
	_check_pose_timing(record, path)
	restart = record['phases'][-1]
	if restart['kind'] != 'return to question' or restart['start_frame'] == 0:
		raise ValueError(f'Missing final return to question after the explanation in {path}')
	held_source_frame = restart['start_frame'] - 1
	movie = directory / 'animation.mp4'
	if not movie.is_file() or movie.stat().st_size == 0:
		raise ValueError(f'Missing completed study movie: {movie}')
	frames = directory / 'frames'
	if delivery.check_frames(frames, COUNT) != SIZE:
		raise ValueError(f'Expected {SIZE[0]}x{SIZE[1]} study frames in {frames}')
	digest = hashlib.sha256(contents).hexdigest()
	return title, digest, held_source_frame


#============================================
def compile_reel() -> pathlib.Path:
	"""Encode a silent, seekable movie that holds each chapter's last explanation."""
	delivery.invalidate_render(OUTPUT)
	directories = [OUTPUT / slug for slug in motion_catalog.SLUGS]
	records = [_completed_study(directory) for directory in directories]
	schedule = delivery.chapter_schedule([(title, COUNT) for title, _, _ in records])
	target = OUTPUT / 'motions.mp4'
	chapters = []
	with tempfile.TemporaryDirectory(prefix='reel_', dir=OUTPUT) as temporary:
		work = pathlib.Path(temporary)
		frames = work / 'frames'
		frames.mkdir()
		for directory, chapter, (_, digest, held_source_frame) in zip(directories, schedule, records, strict=True):
			for index in range(COUNT):
				source_index = min(index, held_source_frame)
				source = directory / 'frames' / f'frame_{source_index:03d}.png'
				link = frames / f'frame_{chapter.start + index:04d}.png'
				link.symlink_to(source.resolve(strict=True))
			chapters.append({'slug': directory.name, 'title': chapter.title,
				'start_frame': chapter.start, 'end_frame': chapter.end,
				'start_seconds': chapter.start / FPS, 'end_seconds': chapter.end / FPS,
				'held_source_frame': held_source_frame,
				'source_record': f'{directory.name}/render.json', 'source_record_sha256': digest})
		movie = work / target.name
		delivery.encode_chaptered(frames, schedule, FPS, SIZE, work / 'chapters.ffmeta', movie)
		for directory, (_, digest, _) in zip(directories, records, strict=True):
			path = directory / 'render.json'
			if not path.is_file() or native.sha256(path) != digest:
				raise ValueError(f'Study completion record changed while assembling the movie: {path}')
		movie.replace(target)
	delivery.publish_render(OUTPUT, {'movie': target.name, 'size': SIZE,
		'frames': schedule[-1].end, 'fps': FPS, 'duration_seconds': schedule[-1].end / FPS,
		'chapters': chapters})
	return target


#============================================
def render(binary: pathlib.Path) -> pathlib.Path:
	"""Build each study in a fresh process before assembling the movie."""
	builders = [native.ROOT / 'builders' / f'build_motion_{slug}.py' for slug in motion_catalog.SLUGS]
	for builder in builders:
		if not builder.is_file():
			raise ValueError(f'Missing molecular motion builder: {builder}')
	delivery.invalidate_render(OUTPUT)
	for builder in builders:
		subprocess.run([sys.executable, str(builder), '--illustrate', str(binary)], check=True)
	target = compile_reel()
	return target


#============================================
def parse_args() -> argparse.Namespace:
	"""Choose a build from the native renderer or assembly from completed studies."""
	parser = argparse.ArgumentParser(description=__doc__)
	mode = parser.add_mutually_exclusive_group(required=True)
	mode.add_argument('-i', '--illustrate', dest='illustrate', type=pathlib.Path,
		help='Build all ten studies using this native renderer')
	mode.add_argument('-r', '--reel-only', dest='reel_only', action='store_true',
		help='Assemble the movie from the existing completed study frames')
	args = parser.parse_args()
	if args.illustrate is not None:
		args.illustrate = args.illustrate.resolve()
		if not args.illustrate.is_file():
			parser.error(f'Cannot find the native renderer at {args.illustrate}')
	return args


#============================================
def main() -> None:
	"""Build the requested delivery and print the chaptered movie path."""
	args = parse_args()
	target = compile_reel() if args.reel_only else render(args.illustrate)
	print(target)


if __name__ == '__main__':
	main()
