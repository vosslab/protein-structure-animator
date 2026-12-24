#!/usr/bin/env python3
"""Protect alpha WebP/poster and opaque white MP4/GIF delivery with real codecs."""

import sys
import pathlib
import tempfile
import subprocess

import PIL.Image


def check_coverage(image: PIL.Image.Image, occupied: int, clear: int) -> None:
	"""The moving square and white foreground stay opaque, including on a clear canvas."""
	alpha = image.getchannel('A')
	assert alpha.getpixel((occupied, 8)) == 255
	assert alpha.getpixel((clear, 8)) == 0
	assert 0 < alpha.getpixel((24, 8)) < 255
	assert alpha.getpixel((40, 8)) == 255


def check_matte(image: PIL.Image.Image) -> None:
	"""Half-transparent black should look gray and the clear area should look white."""
	assert image.convert('RGBA').getchannel('A').getextrema()[0] == 255
	gray = image.convert('L')
	black, shade, white, background = (gray.getpixel((x, 8)) for x in (8, 24, 40, 56))
	assert black < shade < white
	assert abs(background - white) < abs(background - shade)


def main() -> None:
	"""Move an opaque square from left to right past half-black and opaque white patches."""
	repo = pathlib.Path(subprocess.check_output(
		['git', 'rev-parse', '--show-toplevel'], text=True).strip())
	with tempfile.TemporaryDirectory(prefix='encode_alpha_') as directory:
		out = pathlib.Path(directory)
		frames = out / 'frames'
		frames.mkdir()
		for index, left in enumerate((0, 48)):
			image = PIL.Image.new('RGBA', (64, 16))
			image.paste('black', (left, 0, left + 16, 16))
			image.paste((0, 0, 0, 128), (16, 0, 32, 16))
			image.paste('white', (32, 0, 48, 16))
			image.save(frames / f'frame_{index:03d}.png')
		subprocess.run([sys.executable, repo / 'tools/encode_loop.py', frames,
			'--count', '2'], check=True)
		with PIL.Image.open(out / 'animation.webp') as animation:
			assert animation.info['loop'] == 0
			check_coverage(animation, occupied=8, clear=56)
			animation.seek(1)
			check_coverage(animation, occupied=56, clear=8)
		with PIL.Image.open(out / 'poster.webp') as poster:
			check_coverage(poster, occupied=8, clear=56)
		with PIL.Image.open(out / 'animation.gif') as animation:
			assert animation.info['loop'] == 0
			check_matte(animation)
		subprocess.run(['ffmpeg', '-v', 'error', '-i', out / 'animation.mp4',
			'-frames:v', '1', out / 'first.png'], check=True)
		with PIL.Image.open(out / 'first.png') as frame:
			check_matte(frame)
		print('PASS: WebP transparency and movement, white GIF and MP4 backgrounds.')


if __name__ == '__main__':
	main()
