"""Run the standalone media utility through its command-line interface."""

import pathlib
import subprocess
import sys

import protein_animator.native as native


def command(frames: pathlib.Path, count: int) -> list[str]:
	return [sys.executable, str(native.ROOT / 'tools/encode_loop.py'), str(frames),
		'--count', str(count)]


def check_frames(frames: pathlib.Path, count: int) -> tuple[int, int]:
	output = subprocess.check_output(command(frames, count) + ['--check-only'], text=True)
	width, height = output.split()
	return int(width), int(height)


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
