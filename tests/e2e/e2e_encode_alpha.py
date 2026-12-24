#!/usr/bin/env python3
"""Check native and capped image loops with real codecs."""

import sys
import shutil
import pathlib
import tempfile
import subprocess

import PIL.Image


FRAME_SIZE = (64, 16)


def sample_patches(channel: PIL.Image.Image, square_on_right: bool) -> tuple[int, ...]:
	"""Sample the center of each patch in square, shade, white, background order."""
	patch_width = channel.width // 4
	row = channel.height // 2
	left, shade, white, right = (
		channel.getpixel((index * patch_width + patch_width // 2, row)) for index in range(4))
	if square_on_right:
		return right, shade, white, left
	return left, shade, white, right


def check_coverage(image: PIL.Image.Image, square_on_right: bool = False) -> None:
	"""The moving square and white foreground stay opaque on a clear canvas."""
	square, shade, white, background = sample_patches(image.getchannel('A'), square_on_right)
	assert square == 255, 'The moving square should be opaque'
	assert 0 < shade < 255, 'The half-transparent patch should retain partial alpha'
	assert white == 255, 'The white foreground patch should be opaque'
	assert background == 0, 'The empty patch should be clear'


def check_matte(image: PIL.Image.Image, square_on_right: bool = False) -> None:
	"""Half-transparent black should look gray and the clear area should look white."""
	assert image.convert('RGBA').getchannel('A').getextrema()[0] == 255, 'Expected opaque matte'
	black, shade, white, background = sample_patches(image.convert('L'), square_on_right)
	assert black < shade < white, 'The half-transparent patch should appear gray'
	assert abs(background - white) < abs(background - shade), 'The background should appear white'


def check_outputs(loop: pathlib.Path, poster_path: pathlib.Path,
	image_size: tuple[int, int]) -> None:
	"""Decode both loops and verify that the poster and video keep the source dimensions."""
	with PIL.Image.open(loop.with_suffix('.webp')) as animation:
		assert animation.size == image_size, 'Unexpected WebP loop size'
		assert animation.info['loop'] == 0, 'WebP should loop indefinitely'
		assert animation.n_frames == 2, 'Expected both WebP frames'
		check_coverage(animation)
		animation.seek(1)
		check_coverage(animation, square_on_right=True)
	with PIL.Image.open(poster_path) as poster:
		assert poster.size == FRAME_SIZE, 'The poster should keep its native size'
		check_coverage(poster)
	with PIL.Image.open(loop.with_suffix('.gif')) as animation:
		assert animation.size == image_size, 'Unexpected GIF loop size'
		assert animation.info['loop'] == 0, 'GIF should loop indefinitely'
		assert animation.n_frames == 2, 'Expected both GIF frames'
		check_matte(animation)
		animation.seek(1)
		check_matte(animation, square_on_right=True)
	first_frame = loop.parent / 'first.png'
	subprocess.run(['ffmpeg', '-v', 'error', '-i', loop.with_suffix('.mp4'),
		'-frames:v', '1', first_frame], check=True)
	with PIL.Image.open(first_frame) as frame:
		assert frame.size == FRAME_SIZE, 'MP4 should keep its native size'
		check_matte(frame)


def main() -> None:
	"""Move an opaque square from left to right past half-black and opaque white patches."""
	repo = pathlib.Path(subprocess.check_output(
		['git', 'rev-parse', '--show-toplevel'], text=True).strip())
	with tempfile.TemporaryDirectory(prefix='encode_alpha_') as directory:
		out = pathlib.Path(directory)
		frames = out / 'frames'
		frames.mkdir()
		for index, left in enumerate((0, 48)):
			image = PIL.Image.new('RGBA', FRAME_SIZE)
			image.paste('black', (left, 0, left + 16, 16))
			image.paste((0, 0, 0, 128), (16, 0, 32, 16))
			image.paste('white', (32, 0, 48, 16))
			image.save(frames / f'frame_{index:03d}.png')
		for max_side, image_size in ((None, FRAME_SIZE), (32, (32, 8))):
			size_label = f'{image_size[0]}x{image_size[1]}'
			print(f'Checking {size_label} animated WebP and GIF.')
			case_out = out / size_label
			case_frames = case_out / 'frames'
			shutil.copytree(frames, case_frames)
			command = [sys.executable, repo / 'tools/encode_loop.py', case_frames, '--count', '2']
			loop, poster = case_out / 'animation', case_out / 'poster.webp'
			if max_side is not None:
				loop = case_out / 'media' / 'T07_demo'
				poster = loop.parent / 'T07_demo_poster.webp'
				command += ['--image-max-side', str(max_side), '--output-stem', str(loop)]
			subprocess.run(command, check=True)
			check_outputs(loop, poster, image_size)
		print('PASS: default and named outputs, WebP alpha, loop motion, white mattes, native sizes.')


if __name__ == '__main__':
	main()
