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


def encode(frames: pathlib.Path, count: int, fps: int) -> None:
	subprocess.run(command(frames, count) + ['--fps', str(fps)], check=True)
