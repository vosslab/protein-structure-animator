#!/usr/bin/env python3
"""Compose six synchronized capsid tours for a single lecture-slide video."""

import json
import pathlib
import subprocess
import tempfile

import PIL.Image

import protein_animator.capsids as capsids
import protein_animator.native as native
import protein_animator.svg as svg

OUT = native.ROOT / 'output/showcase'
WIDTH, HEIGHT = 1920, 1080
TILES = (
	('1A34', 1, 'Satellite tobacco mosaic virus'),
	('1CWP', 3, 'Cowpea chlorotic mottle virus'),
	('1OHF', 4, 'Nudaurelia omega virus'),
	('1OHG', 7, 'HK97 Head II'),
	('8ZDI', 9, 'Phage Douge'),
	('1UF2', 13, 'Rice dwarf virus (outer P8)'),
)
AXES = (('5', 'Vertex'), ('2', 'Edge midpoint'), ('3', 'Face center'))
INK = '#152f3a'
MUTED = '#405d67'
ACCENT = '#23575f'
RULE = '#ccdadd'
NATIVE_SIZE = 640
TILE_SIZE = 384


#============================================
def tile_center(index: int) -> tuple[int, int]:
	"""Place the existing fixed camera pivot at the center of its lecture tile."""
	row, column = divmod(index, 3)
	center = 340 + column * 620, 292 + row * 456
	return center


#============================================
def backdrop(fold: str, turning: bool, path: pathlib.Path) -> PIL.Image.Image:
	"""Rasterize the fixed slide labels and one state of the live axis cue."""
	art = f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}">'
	art += '<rect width="100%" height="100%" fill="white"/>'
	art += f'<g font-family="Atkinson Hyperlegible Next, sans-serif" fill="{INK}">'
	art += '<text x="64" y="74" font-size="56" font-weight="700">Icosahedral capsid symmetry</text>'
	art += f'<path d="M64 105H1856 M64 563H1856 M64 1019H1856" stroke="{RULE}"/>'
	for index, (axis, feature) in enumerate(AXES):
		left = 880 + index * 328
		label = f'{axis}-fold {feature.lower()}'
		active = axis == fold
		in_transit = active and turning
		fill, stroke, color = 'white', RULE, MUTED
		if active:
			fill, stroke, color = ('#ecf5f5', ACCENT, INK) if turning else (ACCENT, ACCENT, 'white')
		label_y = 44 if in_transit else 61
		art += f'<rect x="{left}" y="18" width="316" height="66" rx="10" fill="{fill}"'
		art += f' stroke="{stroke}" stroke-width="2"/>'
		art += f'<text x="{left + 158}" y="{label_y}" font-size="28" font-weight="700"'
		art += f' fill="{color}" text-anchor="middle">{label}</text>'
		if in_transit:
			art += f'<text x="{left + 158}" y="73" font-size="24" fill="{ACCENT}"'
			art += ' text-anchor="middle">Turning toward this axis</text>'
	for index, (code, t, name) in enumerate(TILES):
		x, y = tile_center(index)
		art += f'<text x="{x}" y="{y + 218}" font-size="38" font-weight="700"'
		art += f' text-anchor="middle">{name}</text>'
		art += f'<text x="{x}" y="{y + 253}" font-size="29" text-anchor="middle">'
		art += f'<tspan font-weight="700">T = {t}</tspan>'
		art += f'<tspan fill="{MUTED}">&#160; &#183; {60 * t} modeled coat positions'
		art += f' &#183; {code}</tspan></text>'
	art += f'<text x="960" y="1057" fill="{MUTED}" font-size="27" text-anchor="middle">'
	art += 'Independently scaled structures</text></g></svg>'
	svg.render(art, path)
	with PIL.Image.open(path) as image:
		background = image.convert('RGBA')
	return background


#============================================
def composite(background: PIL.Image.Image, sources: list[tuple[pathlib.Path, tuple[int, int]]]
		) -> PIL.Image.Image:
	"""Resize native frames around their original pivots and composite onto white."""
	canvas = background.copy()
	for index, (path, crop_origin) in enumerate(sources):
		x, y = tile_center(index)
		native_canvas = PIL.Image.new('RGBA', (NATIVE_SIZE, NATIVE_SIZE))
		# Restore the whole-motion crop to its original position before scaling.
		with PIL.Image.open(path) as image:
			native_canvas.paste(image, crop_origin)
		drawing = native_canvas.resize((TILE_SIZE, TILE_SIZE), PIL.Image.Resampling.LANCZOS)
		offset = x - TILE_SIZE // 2, y - TILE_SIZE // 2
		canvas.alpha_composite(drawing, offset)
	frame = canvas.convert('RGB')
	return frame


#============================================
def cue(index: int, axis_frames: dict[str, int]) -> tuple[str, bool]:
	"""Show a destination cue during a turn and mark an axis only during its hold."""
	for fold, _ in AXES:
		start = axis_frames[fold]
		if index < start:
			return fold, True
		if index < start + capsids.HOLD:
			return fold, False
	return '5', True


#============================================
def tour_schedule() -> tuple[int, dict[str, int]]:
	"""Return the frame count and first held frame of each axis in tour order."""
	count, axis_frames = 0, {}
	for (fold, _), turn in zip(AXES, capsids.TURNS, strict=True):
		axis_frames[fold] = count
		count += capsids.HOLD + turn
	return count, axis_frames


#============================================
def build() -> None:
	"""Use the six completed native frame sequences to write the comparison."""
	count, axis_frames = tour_schedule()
	fps = capsids.FPS
	sources = []
	for code, t, _ in TILES:
		directory = OUT / code
		record = json.loads((directory / 'render.json').read_text())
		if (record['T'], record['frames'], record['fps'], record['axis_frames']) != (
			t, count, fps, axis_frames):
			raise ValueError(f'{code} has incompatible T, timing or symmetry stops. Rebuild its tour.')
		left, top, _, _ = record['crop']
		sources.append((directory / 'frames', (left, top)))
	with tempfile.TemporaryDirectory(dir=OUT) as scratch:
		directory = pathlib.Path(scratch)
		backgrounds = {(fold, turning): backdrop(fold, turning, directory / 'labels.png')
			for fold, _ in AXES for turning in (False, True)}
		movie = directory / 'capsids.mp4'
		poster = directory / 'capsids_poster.webp'
		command = ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo',
			'-pixel_format', 'rgb24', '-video_size', f'{WIDTH}x{HEIGHT}', '-framerate', str(fps),
			'-i', 'pipe:0', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
			'-movflags', '+faststart', movie]
		with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
			previous = None
			for index in range(count):
				state = cue(index, axis_frames)
				if state[1] or state != previous:
					frame_sources = [(frames / f'frame_{index:03d}.png', origin)
						for frames, origin in sources]
					frame = composite(backgrounds[state], frame_sources)
					pixels = frame.tobytes()
					if index == 0:
						frame.save(poster, quality=95)
				encoder.stdin.write(pixels)
				previous = state
			encoder.stdin.close()
			if encoder.wait():
				raise subprocess.CalledProcessError(encoder.returncode, command)
		movie.replace(OUT / movie.name)
		poster.replace(OUT / poster.name)


if __name__ == '__main__':
	build()
