"""Protect the delivery timing from missing or stale frames."""

import runpy
import pathlib
import unittest.mock

import pytest
import PIL.Image


def test_loop_checks_exact_sequence_with_expanded_suffix(tmp_path: pathlib.Path) -> None:
	check_frames = runpy.run_path('tools/encode_loop.py')['check_frames']
	count = 1001
	first_frame = tmp_path / 'frame_000.png'
	PIL.Image.new('RGB', (4, 4)).save(first_frame)
	for index in range(1, count):
		(tmp_path / f'frame_{index:03d}.png').hardlink_to(first_frame)
	assert check_frames(tmp_path, count) == (4, 4)
	(tmp_path / 'frame_063.png').rename(tmp_path / 'frame_1001.png')
	with pytest.raises(ValueError, match='exactly'):
		check_frames(tmp_path, count)


def test_loop_rejects_poster_frame_outside_sequence(tmp_path: pathlib.Path) -> None:
	encode = runpy.run_path('tools/encode_loop.py')['encode']
	with pytest.raises(ValueError, match='poster_frame'):
		encode(tmp_path, 2, 20, poster_frame=2)


def test_loop_uses_selected_poster_frame(tmp_path: pathlib.Path) -> None:
	frames = tmp_path / 'frames'
	frames.mkdir()
	PIL.Image.new('RGBA', (4, 4), 'red').save(frames / 'frame_000.png')
	PIL.Image.new('RGBA', (4, 4), 'blue').save(frames / 'frame_001.png')
	encode = runpy.run_path('tools/encode_loop.py')['encode']
	with unittest.mock.patch('subprocess.run'):
		encode(frames, 2, 20, poster_frame=1)
	with PIL.Image.open(tmp_path / 'poster.webp') as poster:
		red, green, blue, alpha = poster.convert('RGBA').getpixel((2, 2))
	assert blue > red
	assert alpha == 255
