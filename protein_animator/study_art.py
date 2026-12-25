"""Compose a transparent teaching plate around two registered molecular views."""

# Standard library
import io
import shutil
import functools
import itertools
import subprocess

# Third-party modules
import PIL.Image
import PIL.ImageDraw
import PIL.ImageFont

# Local modules
import protein_animator.study as study
import protein_animator.study_projection as projection


MAIN_SIZE = (930, 690)
INSET_SIZE = (570, 460)
_CANVAS = (1600, 900)
_MAIN_AT = (48, 124)
_INSET_AT = (982, 225)
_INK = '#142B3C'
_SECONDARY = '#3C5562'
_ACCENT = '#167676'
_RULE = '#AFBEC3'
_PAPER = '#FFFFFF'
_GEOMETRY_SCALE = 2
_Font = PIL.ImageFont.FreeTypeFont | PIL.ImageFont.ImageFont


#============================================
@functools.cache
def _font_path(bold: bool) -> str | None:
	"""Resolve the preferred face through the same font catalog as the SVG renderer."""
	if shutil.which('fc-match') is None:
		return None
	style = 'Bold' if bold else 'Regular'
	result = subprocess.run(
		['fc-match', '-f', '%{family}\n%{file}', f'Atkinson Hyperlegible Next:style={style}'],
		check=True, capture_output=True, text=True)
	family, _, path = result.stdout.partition('\n')
	if family.split(',')[0] != 'Atkinson Hyperlegible Next':
		return None
	return path


#============================================
@functools.lru_cache(maxsize=96)
def _load_font(path: str | None, size: int, bold: bool) -> _Font:
	"""Choose a font weight in both static and variable faces."""
	if path is None:
		return PIL.ImageFont.load_default(size=size)
	font = PIL.ImageFont.truetype(path, size)
	try:
		variations = font.get_variation_names()
	except OSError:
		return font
	style = b'Bold' if bold else b'Regular'
	if style in variations:
		font.set_variation_by_name(style)
	return font


#============================================
@functools.lru_cache(maxsize=128)
def _glyph_font(char: str, bold: bool) -> str | None:
	"""Use the system font fallback for characters missing from the preferred face."""
	path = _font_path(bold)
	if char.isascii() or shutil.which('fc-match') is None:
		return path
	font = _load_font(path, 24, bold)
	if bytes(font.getmask(char)) != bytes(font.getmask('\U0010ffff')):
		return path
	style = 'Bold' if bold else 'Regular'
	result = subprocess.run(
		['fc-match', '-f', '%{file}', f':style={style}:charset={ord(char):x}'],
		check=True, capture_output=True, text=True)
	return result.stdout


#============================================
@functools.lru_cache(maxsize=512)
def _text_runs(text: str, size: int, bold: bool) -> tuple[tuple[str, _Font, float], ...]:
	"""Keep adjacent characters in the same face shaped and kerned together."""
	runs = []
	for path, group in itertools.groupby(text, key=lambda char: _glyph_font(char, bold)):
		run = ''.join(group)
		font = _load_font(path, size, bold)
		runs.append((run, font, font.getlength(run)))
	return tuple(runs)


#============================================
def _bounds(runs: tuple[tuple[str, _Font, float], ...]) -> tuple[float, int, int]:
	"""Measure the width and ink height relative to the shared baseline."""
	width, top, bottom = 0., 0, 0
	for text, font, advance in runs:
		_, ink_top, _, ink_bottom = font.getbbox(text, anchor='ls')
		width += advance
		top = min(top, ink_top)
		bottom = max(bottom, ink_bottom)
	return width, top, bottom


#============================================
def _set_text(draw: PIL.ImageDraw.ImageDraw, runs: tuple[tuple[str, _Font, float], ...],
	at: tuple[float, float], ink: str) -> None:
	"""Draw text from a baseline and use a light keyline on a transparent slide."""
	x, baseline = at
	for text, font, advance in runs:
		draw.text((x, baseline), text, font=font, fill=ink, anchor='ls',
			stroke_width=2, stroke_fill=_PAPER)
		x += advance


#============================================
def _lines(text: str, size: int, bold: bool,
	width: int, count: int) -> list[str]:
	"""Find a readable one- or two-line arrangement within a fixed column."""
	if sum(run[2] for run in _text_runs(text, size, bold)) <= width:
		return [text]
	if count == 1:
		return []
	words = text.split()
	candidates = []
	for index in range(1, len(words)):
		first = ' '.join(words[:index])
		second = ' '.join(words[index:])
		first_width = sum(run[2] for run in _text_runs(first, size, bold))
		second_width = sum(run[2] for run in _text_runs(second, size, bold))
		if max(first_width, second_width) <= width:
			candidates.append((abs(first_width - second_width), first, second))
	if not candidates:
		return []
	_, first, second = min(candidates)
	return [first, second]


#============================================
def _type(draw: PIL.ImageDraw.ImageDraw, text: str, at: tuple[int, int], width: int,
	size: int, minimum: int, *, bold: bool = False, count: int = 1, ink: str = _INK,
	center_rows: bool = False) -> None:
	"""Set display copy to its largest fitting size within the available rows."""
	for selected in range(size, minimum - 1, -1):
		lines = _lines(text, selected, bold, width, count)
		if lines:
			break
	else:
		raise ValueError(f'Study text exceeds its column at {minimum}px: {text!r}')
	x, y = at
	if center_rows:
		y -= (len(lines) - 1) * (selected + 5) // 2
	for index, line in enumerate(lines):
		runs = _text_runs(line, selected, bold)
		_, top, _ = _bounds(runs)
		baseline = y + index * (selected + 5) - top
		_set_text(draw, runs, (x, baseline), ink)


#============================================
def _state_index(draw: PIL.ImageDraw.ImageDraw, count: int, position: float) -> None:
	"""Mark the comparison pose amid the fixed experimental positions."""
	left, right, y = 1004, 1552, 140
	draw.line((left, y, right, y), fill=_RULE, width=2)
	for index in range(count):
		x = left + (right - left) * index / (count - 1)
		draw.line((x, y - 4, x, y + 4), fill=_SECONDARY, width=2)
	cursor = left + (right - left) * position
	draw.ellipse((cursor - 5, y - 5, cursor + 5, y + 5), fill=_ACCENT)


#============================================
def _copy(canvas: PIL.Image.Image, lesson: study.Study, state: study.State,
	question: bool, position: float) -> None:
	"""Set the teaching hierarchy and state cue without an opaque page background."""
	draw = PIL.ImageDraw.Draw(canvas)
	_type(draw, lesson.title, (48, 32), 924, 66, 38, bold=True)
	_type(draw, state.name, (1004, 33), 548, 40, 28, bold=True)
	_type(draw, state.source, (1004, 82), 548, 28, 25, ink=_SECONDARY)
	draw.line((48, 113, 1552, 113), fill=_RULE, width=2)
	_state_index(draw, len(lesson.states), position)

	_type(draw, lesson.detail_title, (1004, 177), 548, 40, 32, bold=True, ink=_ACCENT)
	_type(draw, state.detail, (1004, 703), 548, 31, 28, count=2, ink=_SECONDARY)

	draw.line((48, 816, 1552, 816), fill=_RULE, width=2)
	draw.line((49, 836, 49, 872), fill=_ACCENT, width=5)
	cue = lesson.question if question else state.caption
	_type(draw, cue, (70, 841), 1482, 36, 30, count=2, bold=question, center_rows=True)


#============================================
def _leader(draw: PIL.ImageDraw.ImageDraw, start: tuple[float, float],
	end: tuple[float, float], color: str) -> None:
	"""Draw a slim antialiased guide with a light keyline over dense structure."""
	line = tuple(value * _GEOMETRY_SCALE for value in (*start, *end))
	draw.line(line, fill=_PAPER, width=7)
	draw.line(line, fill=color, width=4)


#============================================
def _dot(draw: PIL.ImageDraw.ImageDraw, point: tuple[float, float], color: str) -> None:
	"""Mark the exact projection of a landmark."""
	x, y = point
	radius = 5
	bounds = tuple(value * _GEOMETRY_SCALE for value in (x - radius, y - radius, x + radius, y + radius))
	draw.ellipse(bounds, fill=color, outline=_PAPER, width=2)


#============================================
@functools.lru_cache(maxsize=8)
def _backdrop(size: tuple[int, int], fragment: str) -> PIL.Image.Image:
	"""Rasterize a local SVG backdrop while keeping its alpha and panel origin."""
	width, height = size
	markup = (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}">{fragment}</svg>')
	result = subprocess.run(['rsvg-convert'], input=markup.encode(), capture_output=True, check=True)
	with PIL.Image.open(io.BytesIO(result.stdout)) as rendered:
		image = rendered.convert('RGBA')
	return image


#============================================
def _annotations(image: PIL.Image.Image, panel: study.Panel, camera: projection.Camera) -> PIL.Image.Image:
	"""Draw projected spans and pin leaders before the text so labels stay clear."""
	if panel.backdrop is not None:
		fragment = panel.backdrop(camera.point, image.size)
		image = PIL.Image.alpha_composite(_backdrop(image.size, fragment), image)
	if not (panel.spans or panel.pins):
		return image
	width, height = image.size
	geometry = PIL.Image.new('RGBA', (width * _GEOMETRY_SCALE, height * _GEOMETRY_SCALE))
	guide = PIL.ImageDraw.Draw(geometry)
	for span in panel.spans:
		start, end = camera.point(span.a), camera.point(span.b)
		_leader(guide, start, end, span.color)
		_dot(guide, start, span.color)
		_dot(guide, end, span.color)

	labels = PIL.Image.new('RGBA', image.size)
	copy = PIL.ImageDraw.Draw(labels)
	for pin in panel.pins:
		point = camera.point(pin.point)
		center_x, center_y = pin.at[0] * width, pin.at[1] * height
		runs = _text_runs(pin.text, 29, True)
		text_width, top, bottom = _bounds(runs)
		half_width, half_height = text_width / 2 + 5, (bottom - top) / 2 + 5
		center_x = min(width - half_width, max(half_width, center_x))
		center_y = min(height - half_height, max(half_height, center_y))
		delta_x, delta_y = point[0] - center_x, point[1] - center_y
		# Find the first intersection with a padded box around the label.
		ray_ratio = max(abs(delta_x) / half_width, abs(delta_y) / half_height)
		if ray_ratio > 1:
			end = (center_x + delta_x / ray_ratio, center_y + delta_y / ray_ratio)
			_leader(guide, point, end, pin.color)
		_dot(guide, point, pin.color)
		_set_text(copy, runs, (center_x - text_width / 2, center_y - (top + bottom) / 2), _INK)

	art = PIL.Image.alpha_composite(image, geometry.resize(image.size, PIL.Image.Resampling.LANCZOS))
	art.alpha_composite(labels)
	return art


#============================================
def compose(lesson: study.Study, state: study.State, main: PIL.Image.Image, inset: PIL.Image.Image,
	main_camera: projection.Camera, inset_camera: projection.Camera, *, question: bool,
	position: float) -> PIL.Image.Image:
	"""Place the aligned RGBA views and their authored teaching cues on one frame."""
	if main.size != MAIN_SIZE or inset.size != INSET_SIZE:
		raise ValueError('Study art requires the fixed main and inset camera dimensions.')
	canvas = PIL.Image.new('RGBA', _CANVAS)
	canvas.alpha_composite(_annotations(main, state.main, main_camera), _MAIN_AT)
	canvas.alpha_composite(_annotations(inset, state.inset, inset_camera), _INSET_AT)
	_copy(canvas, lesson, state, question, position)
	return canvas
