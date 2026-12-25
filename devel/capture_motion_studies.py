#!/usr/bin/env python3
"""Refresh the molecular motion gallery from completed study renders."""

# Standard Library
import os
import json
import pathlib
import argparse
import tempfile

# PIP3 modules
import PIL.Image
import PIL.features

# Local repo modules
import tools.encode_loop as encode_loop
import builders.motion_catalog as motion_catalog
import protein_animator.native as native

FRAME_COUNT = 300
FRAME_RATE = 20
SOURCE_SIZE = (1600, 900)
PREVIEW_SIZE = (960, 540)
MAX_PREVIEW_BYTES = 20 * 1024 * 1024


#============================================
def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('-s', '--slug', dest='slug', choices=motion_catalog.SLUGS,
		help='Refresh one study. The default refreshes the whole gallery.')
	return parser.parse_args()


#============================================
def scaled_frame(path: pathlib.Path) -> PIL.Image.Image:
	"""Downsample the authored canvas with its original alpha channel."""
	with PIL.Image.open(path) as image:
		if image.format != 'PNG' or image.mode != 'RGBA' or image.size != SOURCE_SIZE:
			raise ValueError(f'Expected a {SOURCE_SIZE[0]} x {SOURCE_SIZE[1]} RGBA PNG at {path}')
		preview = image.resize(PREVIEW_SIZE, PIL.Image.Resampling.LANCZOS)
	return preview


#============================================
def preview_frames(directory: pathlib.Path) -> tuple[list[PIL.Image.Image], list[int]]:
	"""Retain every source tick while coalescing consecutive hard-linked holds."""
	frames = []
	durations = []
	previous = None
	tick_ms = 1000 // FRAME_RATE
	for index in range(FRAME_COUNT):
		path = directory / f'frame_{index:03d}.png'
		current = path.stat()
		if previous is not None and os.path.samestat(previous, current):
			durations[-1] += tick_ms
		else:
			frames.append(scaled_frame(path))
			durations.append(tick_ms)
		previous = current
	return frames, durations


#============================================
def check_previews(animation: pathlib.Path, poster: pathlib.Path) -> None:
	"""Decode both outputs and confirm the fixed canvas, alpha and looping time."""
	for path in (animation, poster):
		if path.stat().st_size >= MAX_PREVIEW_BYTES:
			raise ValueError(f'Documentation preview must be under 20 MiB ({path.name})')
		with PIL.Image.open(path) as image:
			if image.size != PREVIEW_SIZE or image.mode != 'RGBA':
				raise ValueError(f'Incorrect preview canvas or missing alpha in {path.name}')
			if path == animation:
				if not image.is_animated or image.info['loop'] != 0:
					raise ValueError(f'Expected a continuously looping animation in {path.name}')
				duration = 0
				for index in range(image.n_frames):
					image.seek(index)
					image.load()
					duration += image.info['duration']
				if duration != 1000 * FRAME_COUNT // FRAME_RATE:
					raise ValueError(f'Unexpected {duration} ms loop duration in {path.name}')
			else:
				image.load()


#============================================
def capture(source: pathlib.Path, destination: pathlib.Path) -> None:
	"""Encode a completed render and stage both files before replacing the preview pair."""
	manifest = source / 'render.json'
	frames_dir = source / 'frames'
	with manifest.open(encoding='utf-8') as completed:
		receipt = os.fstat(completed.fileno())
		record = json.load(completed)
		if (record['slug'], record['frames'], record['fps'], record['duration_seconds']) != (
			source.name, FRAME_COUNT, FRAME_RATE, FRAME_COUNT / FRAME_RATE
		):
			raise ValueError(f'Expected a complete 15-second study at 20 fps in {manifest}')
		poster_frame = record['poster_frame']
		if type(poster_frame) is not int or not 0 <= poster_frame < FRAME_COUNT:
			raise ValueError(f'Invalid zero-based poster_frame in {manifest}')
		if encode_loop.check_frames(frames_dir, FRAME_COUNT) != SOURCE_SIZE:
			raise ValueError(f'Unexpected study canvas in {frames_dir}')
		frames, durations = preview_frames(frames_dir)
		still = scaled_frame(frames_dir / f'frame_{poster_frame:03d}.png')
		destination.mkdir(parents=True, exist_ok=True)
		with tempfile.TemporaryDirectory(prefix='.capture_', dir=destination) as temporary:
			staging = pathlib.Path(temporary)
			animation = staging / f'{source.name}_demo.webp'
			poster = staging / f'{source.name}_poster.webp'
			frames[0].save(animation, save_all=True, append_images=frames[1:],
				quality=90, method=4, minimize_size=True, loop=0, duration=durations)
			still.save(poster, quality=90, method=4)
			check_previews(animation, poster)
			if not os.path.samestat(receipt, manifest.stat()):
				raise ValueError(f'Study was rebuilt during capture ({manifest})')
			for path in (animation, poster):
				published = destination / path.name
				path.replace(published)
				print(f'Wrote {published}')


#============================================
def main() -> None:
	args = parse_args()
	if not PIL.features.check('webp'):
		raise RuntimeError('Install Pillow with WebP support before capturing documentation previews.')
	slugs = (args.slug,) if args.slug is not None else motion_catalog.SLUGS
	sources = native.ROOT / 'output' / 'molecular_motions'
	destination = native.ROOT / 'docs' / 'animations' / 'motions'
	for slug in slugs:
		print(f'Capturing {slug}')
		capture(sources / slug, destination)


if __name__ == '__main__':
	main()
