#!/usr/bin/env python3
"""Compose nine synchronized capsid tours for a single lecture-slide video."""

import json
import pathlib
import subprocess
import tempfile
import xml.sax.saxutils

import PIL.Image

import builders.build_ccmv as build_ccmv
import builders.build_douge as build_douge
import builders.build_hk97 as build_hk97
import builders.build_nomega as build_nomega
import builders.build_pm2 as build_pm2
import builders.build_rice_dwarf as build_rice_dwarf
import builders.build_sputnik as build_sputnik
import builders.build_stiv as build_stiv
import builders.build_stmv as build_stmv
import protein_animator.capsids as capsids
import protein_animator.native as native
import protein_animator.svg as svg

OUT = native.ROOT / 'output/showcase'
WIDTH, HEIGHT = 1920, 1080
TOURS = (
	build_stmv, build_ccmv, build_nomega,
	build_hk97, build_douge, build_rice_dwarf,
	build_pm2, build_sputnik, build_stiv,
)
AXES = (('5', 'Vertex'), ('2', 'Edge midpoint'), ('3', 'Face center'))
CLASS_DESCRIPTIONS = {'I': 'straight', 'II': 'equal steps'}
INK = '#152f3a'
MUTED = '#405d67'
ACCENT = '#23575f'
RULE = '#d7e2e4'
H_COLOR = '#146665'
K_COLOR = '#9d482a'
LEFT, TOP = 48, 104
CELL_WIDTH, CELL_HEIGHT = 608, 308
CUE_WIDTH, CUE_GAP = 288, 12
WALK_STEP = 22
WALK_DIAGONAL_Y = WALK_STEP * 3 ** 0.5 / 2
NATIVE_SIZE = 640
TILE_SIZE = 306


#============================================
def tile_center(index: int) -> tuple[int, int]:
	"""Place the fixed camera pivot on the image side of its lecture tile."""
	row, column = divmod(index, 3)
	center = LEFT + column * CELL_WIDTH + TILE_SIZE // 2, TOP + row * CELL_HEIGHT + CELL_HEIGHT // 2
	return center


#============================================
def axis_cue(fold: str, turning: bool) -> str:
	"""Draw the held axis or the destination of the current turn."""
	art = ''
	row_left = WIDTH - LEFT - len(AXES) * CUE_WIDTH - (len(AXES) - 1) * CUE_GAP
	for index, (axis, feature) in enumerate(AXES):
		left = row_left + index * (CUE_WIDTH + CUE_GAP)
		center = left + CUE_WIDTH // 2
		label = f'{axis}-fold {feature.lower()}'
		active = axis == fold
		in_transit = active and turning
		fill, stroke, color = 'white', RULE, MUTED
		if active:
			fill, stroke, color = ('#ecf5f5', ACCENT, INK) if turning else (ACCENT, ACCENT, 'white')
		label_y = 68 if in_transit else 62
		art += f'<rect x="{left}" y="21" width="{CUE_WIDTH}" height="62" rx="8" fill="{fill}"'
		art += f' stroke="{stroke}" stroke-width="2"/>'
		art += f'<text x="{center}" y="{label_y}" font-size="26" font-weight="700"'
		art += f' fill="{color}" text-anchor="middle">{label}</text>'
		if in_transit:
			art += f'<text x="{center}" y="42" font-size="21" fill="{ACCENT}"'
			art += ' text-anchor="middle">Turning toward</text>'
	return art


#============================================
def lattice_walk(capsid: capsids.Capsid, x: int, y: float) -> str:
	"""Draw the outside view of a walk, with (x, y) at its upper left."""
	h, k = capsid.h, capsid.k
	diagonal_y = WALK_DIAGONAL_Y
	# SVG y increases downward. Start a left turn lower to keep the same bounds.
	start_y = float(y)
	if capsid.hand == 'left':
		start_y += k * diagonal_y
		diagonal_y = -diagonal_y
	first = [(x + n * WALK_STEP, start_y) for n in range(h + 1)]
	second = [(x + (h + n / 2) * WALK_STEP, start_y + n * diagonal_y) for n in range(k + 1)]
	art = ''
	for points, color in ((first, H_COLOR), (second, K_COLOR)):
		if len(points) == 1:
			continue
		coordinates = ' '.join(f'{px:.2f},{py:.2f}' for px, py in points)
		art += f'<polyline points="{coordinates}" fill="none" stroke="{color}" stroke-width="2.5"/>'
		for px, py in points:
			art += f'<circle cx="{px:.2f}" cy="{py:.2f}" r="3.5" fill="white"'
			art += f' stroke="{color}" stroke-width="2.5"/>'
	art += f'<circle cx="{x:.2f}" cy="{start_y:.2f}" r="4" fill="{INK}"/>'
	end_x, end_y = second[-1]
	art += f'<circle cx="{end_x:.2f}" cy="{end_y:.2f}" r="4" fill="{INK}"/>'
	return art


#============================================
def tile_labels(capsid: capsids.Capsid, x: int, y: int) -> str:
	"""Set the name, triangulation class and step diagram beside the coat."""
	lines = (capsid.name,)
	if len(capsid.name) > 20:
		spaces = (index for index, character in enumerate(capsid.name) if character == ' ')
		midpoint = len(capsid.name) // 2
		split = min(spaces, key=lambda index: (abs(midpoint - index), -index))
		lines = capsid.name[:split], capsid.name[split + 1:]
	name_y = y - 28 - (len(lines) - 1) * 32
	art = f'<text x="{x}" y="{name_y - 33}" font-size="21" fill="{MUTED}">PDB {capsid.code}</text>'
	for index, line in enumerate(lines):
		name = xml.sax.saxutils.escape(line)
		art += f'<text x="{x}" y="{name_y + index * 32}" font-size="29" font-weight="700">{name}</text>'
	art += f'<text x="{x}" y="{y + 29}" font-size="40" font-weight="700">{capsid.label}</text>'
	class_label = capsid.class_label
	if capsid.hand is None:
		class_label += f' &#183; {CLASS_DESCRIPTIONS[capsid.lattice_class]}'
	class_baseline = y + 68
	art += f'<text x="{x}" y="{class_baseline}" font-size="25" fill="{MUTED}">'
	art += f'{class_label}</text>'
	step_baseline = y + 103
	art += f'<text x="{x}" y="{step_baseline}" font-size="25" font-weight="700">'
	art += f'<tspan fill="{H_COLOR}">h = {capsid.h}</tspan>'
	art += f'<tspan x="{x + 78}" fill="{K_COLOR}"> k = {capsid.k}</tspan></text>'
	# Center the walk on the step labels, leaving room below the class text for its dots.
	upper_y = max(class_baseline + 10, step_baseline - 9 - capsid.k * WALK_DIAGONAL_Y / 2)
	art += lattice_walk(capsid, x + 152, upper_y)
	return art


#============================================
def backdrop(fold: str, turning: bool, path: pathlib.Path) -> PIL.Image.Image:
	"""Rasterize the fixed slide labels and one state of the live axis cue."""
	right = WIDTH - LEFT
	bottom = TOP + 3 * CELL_HEIGHT
	art = f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}">'
	art += '<rect width="100%" height="100%" fill="white"/>'
	art += f'<g font-family="Atkinson Hyperlegible Next, sans-serif" fill="{INK}">'
	art += f'<text x="{LEFT}" y="69" font-size="52" font-weight="700">Icosahedral capsid symmetry</text>'
	art += axis_cue(fold, turning)
	for y in range(TOP, bottom + 1, CELL_HEIGHT):
		art += f'<path d="M{LEFT} {y}H{right}" stroke="{RULE}"/>'
	for x in range(LEFT + CELL_WIDTH, right, CELL_WIDTH):
		art += f'<path d="M{x} {TOP}V{bottom}" stroke="{RULE}"/>'
	for index, tour in enumerate(TOURS):
		x, y = tile_center(index)
		art += tile_labels(tour.CAPSID, x + TILE_SIZE // 2 + 13, y)
	art += f'<text x="{LEFT}" y="1061" fill="{MUTED}" font-size="24">'
	art += 'Schematic lattice walks between neighboring fivefold vertices, viewed from outside</text>'
	art += f'<text x="{right}" y="1061" fill="{MUTED}" font-size="24" text-anchor="end">'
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
def read_completed_tour(capsid: capsids.Capsid) -> dict:
	"""Read the completion record and check its schedule and native canvas crop."""
	code = capsid.code
	path = OUT / code / 'render.json'
	if not path.is_file():
		raise FileNotFoundError(f'{code} needs a completed tour with {path}')
	record = json.loads(path.read_text())
	count, axis_frames = tour_schedule()
	if (record['T'], record.get('pseudo', False), record['frames'], record['fps'],
		record['axis_frames']) != (capsid.t, capsid.pseudo, count, capsids.FPS, axis_frames):
		raise ValueError(
			f'{code} has incompatible triangulation, timing or symmetry stops. Rebuild its tour.')
	left, top, right, bottom = record['crop']
	if not (0 <= left < right <= NATIVE_SIZE and 0 <= top < bottom <= NATIVE_SIZE):
		raise ValueError(f'{code} tour crop extends beyond its native canvas')
	return record


#============================================
def build() -> None:
	"""Use the nine completed native frame sequences to write the comparison."""
	count, axis_frames = tour_schedule()
	fps = capsids.FPS
	sources = []
	for tour in TOURS:
		record = read_completed_tour(tour.CAPSID)
		left, top, _, _ = record['crop']
		sources.append((OUT / tour.CAPSID.code / 'frames', (left, top)))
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
