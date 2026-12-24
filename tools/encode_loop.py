#!/usr/bin/env python3
"""Encode a teaching loop into MP4, WebP, and GIF."""

import pathlib
import argparse
import subprocess

import PIL.Image


def check_frames(directory: pathlib.Path, expected_count: int = 125) -> tuple[int, int]:
	"""Reject gaps, stale extra frames, odd dimensions, and changing image size."""
	expected = [directory / f'frame_{i:03d}.png' for i in range(expected_count)]
	if set(directory.glob('frame_*.png')) != set(expected):
		last = expected_count - 1
		raise ValueError(f'Expected exactly frame_000.png through frame_{last:03d}.png')
	with PIL.Image.open(expected[0]) as image:
		size = image.size
	if any(d % 2 for d in size):
		raise ValueError('H.264 requires even image dimensions')
	for filename in expected:
		with PIL.Image.open(filename) as image:
			if image.size != size:
				raise ValueError(f'Frame size changed: {filename}')
			image.verify()
	return size


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('frames', type=pathlib.Path)
	parser.add_argument('--check-only', action='store_true', help='Print validated width and height')
	parser.add_argument("--count", type=int, default=125)
	parser.add_argument("--fps", type=int, default=25)
	parser.add_argument('--poster-frame', type=int, default=0,
		help='Zero-based PNG frame to use for the poster')
	parser.add_argument('-s', '--image-max-side', dest='image_max_side', type=int,
		help='Fit the animated WebP and GIF within this many pixels per side')
	parser.add_argument('-o', '--output-stem', dest='output_stem', type=pathlib.Path,
		help='Output path without an extension, including the destination directory')
	args = parser.parse_args()
	if args.count < 1 or args.fps < 1:
		parser.error("Frame count and frame rate must be positive")
	if not 0 <= args.poster_frame < args.count:
		parser.error('--poster-frame must name a frame from 0 through --count - 1')
	if args.image_max_side is not None and args.image_max_side < 2:
		parser.error('--image-max-side must be at least 2 pixels')
	if args.check_only:
		print(*check_frames(args.frames, args.count))
		return
	encode(args.frames, args.count, args.fps, poster_frame=args.poster_frame,
		image_max_side=args.image_max_side, output_stem=args.output_stem)


def encode(frames: pathlib.Path, count: int, fps: int, *, poster_frame: int = 0,
	image_max_side: int | None = None, output_stem: pathlib.Path | None = None) -> None:
	"""Encode loops and a poster with an optional custom stem and animated image size limit."""
	if not 0 <= poster_frame < count:
		raise ValueError(f'poster_frame must be from 0 through {count - 1}')
	if image_max_side is not None and image_max_side < 2:
		raise ValueError('image_max_side must be at least 2 pixels')
	width, height = check_frames(frames, count)
	if output_stem is None:
		out, loop_name, poster_name = frames.parent, 'animation', 'poster.webp'
	else:
		out, loop_name = output_stem.parent, output_stem.name
		poster_name = f'{loop_name}_poster.webp'
		out.mkdir(parents=True, exist_ok=True)
	command = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-framerate', str(fps),
		'-i', str(frames / 'frame_%03d.png')]
	# Opaque delivery formats need a matte before alpha is discarded.
	opaque_command = command + ['-f', 'lavfi', '-i',
		f'color=c=white:s={width}x{height}:r={fps}']
	composite = '[1:v][0:v]overlay=shortest=1:format=auto'
	webp_filter = []
	gif_source = composite
	if image_max_side is not None and max(width, height) > image_max_side:
		ratio = image_max_side / max(width, height)
		# Round to even dimensions and retain at least two pixels on the shorter side.
		image_width = max(2, round(width * ratio) // 2 * 2)
		image_height = max(2, round(height * ratio) // 2 * 2)
		resize = f'scale={image_width}:{image_height}:flags=lanczos'
		# Resize premultiplied color to keep transparent edges clean on any background.
		webp_filter = ['-vf', 'format=gbrap16le,premultiply=inplace=1,'
			+ resize + ',format=gbrap16le,unpremultiply=inplace=1,format=rgba']
		gif_source += ',' + resize
	# ASVS 1.2.5: pass paths as argv, without an interpolated shell command.
	subprocess.run(opaque_command + ['-filter_complex', composite,
		'-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
		'-movflags', '+faststart', str(out / f'{loop_name}.mp4')], check=True)
	subprocess.run(command + webp_filter + ['-c:v', 'libwebp_anim', '-quality', '95', '-loop', '0',
		str(out / f'{loop_name}.webp')], check=True)
	subprocess.run(opaque_command + ['-filter_complex',
		gif_source + ',split[a][b];[a]palettegen=stats_mode=full[p];'
		'[b][p]paletteuse=dither=sierra2_4a',
		'-loop', '0', str(out / f'{loop_name}.gif')], check=True)
	poster = frames / f'frame_{poster_frame:03d}.png'
	with PIL.Image.open(poster) as image:
		image.save(out / poster_name, quality=95)


if __name__ == '__main__':
	main()
