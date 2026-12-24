#!/usr/bin/env python3
"""Lay reviewed h and k walks over the twofold holds of nine completed capsid tours."""

# Standard Library
import json
import math
import pathlib
import tempfile

# PIP3 modules
import numpy
import PIL.Image

# Local repo modules
import builders.capsid_catalog as capsid_catalog
import builders.build_capsid_comparison as comparison
import protein_animator.capsid_shell as capsid_shell
import protein_animator.capsids as capsids
import protein_animator.native as native
import protein_animator.svg as svg

SOURCES = native.ROOT / 'docs/figures/capsid_plates/walks.json'
DESTINATION = native.ROOT / 'docs/figures/capsid_walks.webp'


#============================================
def site_centers(code: str, shell: capsid_shell.Shell, walk: list) -> numpy.ndarray:
	"""Average deposited chain copies per group, then weight groups equally per site."""
	copy_centers = shell.copy_centers
	if any((label, operation) not in copy_centers
		for site in walk for group in site for label, operation in group):
		raise ValueError(f'{code} walk cites a chain or operation outside its twofold scene')
	centers = []
	for site in walk:
		# Ordinary sites name one capsomer group. Rice dwarf names surrounding P8 trimers.
		group_centers = []
		for group in site:
			copies = [copy_centers[label, operation] for label, operation in group]
			group_centers.append(numpy.mean(copies, axis=0))
		centers.append(numpy.mean(group_centers, axis=0))
	result = numpy.array(centers)
	return result


#============================================
def native_projection(centers: numpy.ndarray, scene: dict) -> numpy.ndarray:
	"""Map angstrom coordinates to renderer column and row on the full canvas."""
	camera = numpy.array([native.rotated(point, scene['orientation']) for point in centers])
	framing = scene['framing']
	position = (camera - framing['center'] + scene['translation']) * framing['scale']
	# Native camera X is raster Y (row) and camera Y is raster X (column).
	points = position[:, [1, 0]] + [scene['width'] / 2, scene['height'] / 2]
	return points


#============================================
def tile_projection(points: numpy.ndarray, origin: tuple[int, int]) -> numpy.ndarray:
	"""Rotate the continuous full-canvas coordinates by the same quarter turn as the PNG."""
	turn = numpy.column_stack((points[:, 1], native.CANVAS_SIZE - points[:, 0]))
	placed = turn * (comparison.TILE_SIZE / native.CANVAS_SIZE) + origin
	return placed


#============================================
def tour_panel(capsid: capsids.Capsid, walk: list) -> tuple[PIL.Image.Image, numpy.ndarray]:
	"""Read a completed tour and restore the matched image and geometry for its held view."""
	code = capsid.code
	directory = capsids.OUT / code
	record = capsids.read_completed_tour(capsid)
	if len(walk) != capsid.h + capsid.k + 1:
		raise ValueError(f'{code} walk does not match the labeled step count')
	frame = f'frame_{capsids.TOUR.starts[2]:03d}'
	scene = json.loads((directory / 'scenes' / f'{frame}.json').read_text())
	size = native.CANVAS_SIZE
	if (scene['width'], scene['height'], scene['model'], scene['assembly']) != (size, size, 1, '1'):
		raise ValueError(f'{code} needs its model 1, assembly 1 native canvas')
	chains = ''.join(rule['selector']['chain']['id'] for rule in scene['atom_rules']
		if not rule['omit'])
	shell = capsid_shell.load(code, chains)
	if record['source'] != native.sha256(shell.source):
		raise ValueError(f'{code} tour uses a different input. Rebuild its tour.')
	points = native_projection(site_centers(code, shell, walk), scene)
	left, top, right, bottom = record['crop']
	panel = PIL.Image.new('RGBA', (size, size))
	with PIL.Image.open(directory / 'frames' / f'{frame}.png') as image:
		if image.mode != 'RGBA' or image.size != (right - left, bottom - top):
			raise ValueError(f'{code} twofold frame does not match its transparent tour crop')
		panel.paste(image, (left, top))
	turned = panel.transpose(PIL.Image.Transpose.ROTATE_90)
	tile_size = comparison.TILE_SIZE
	drawing = turned.resize((tile_size, tile_size), PIL.Image.Resampling.LANCZOS)
	return drawing, points


#============================================
def site_marker(x: float, y: float, vertex: bool, scale: float = 1) -> str:
	"""Mark an axial endpoint with a pentagon and an intermediate site with a ring."""
	if vertex:
		radius = 7.6 * scale
		corners = []
		for index in range(5):
			angle = math.tau * index / 5 - math.pi / 2
			corners.append(f'{x + radius * math.cos(angle):.2f},{y + radius * math.sin(angle):.2f}')
		shape = f'<polygon points="{" ".join(corners)}"'
	else:
		shape = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{3.5 * scale:.2f}"'
	art = shape + f' fill="white" stroke="white" stroke-width="{5.6 * scale}"/>'
	art += shape + f' fill="white" stroke="{comparison.INK}" stroke-width="{2.5 * scale}"/>'
	return art


#============================================
def walk_overlay(points: numpy.ndarray, h: int) -> str:
	"""Draw a continuous white outline behind both step colors."""
	coordinates = [f'{x:.2f},{y:.2f}' for x, y in points]
	art = f'<polyline points="{" ".join(coordinates)}" fill="none" stroke="white" stroke-width="8.6"/>'
	for steps, color in ((coordinates[:h + 1], comparison.H_COLOR),
			(coordinates[h:], comparison.K_COLOR)):
		if len(steps) > 1:
			art += f'<polyline points="{" ".join(steps)}" fill="none" stroke="{color}" stroke-width="4.6"/>'
	for index, (x, y) in enumerate(points):
		art += site_marker(x, y, index in (0, len(points) - 1))
	return art


#============================================
def annotation(paths: list[numpy.ndarray]) -> str:
	"""Keep the comparison's grid and labels, with the path and ideal key in each tile."""
	left, right = comparison.LEFT, comparison.WIDTH - comparison.LEFT
	top = comparison.TOP
	bottom = top + 3 * comparison.CELL_HEIGHT
	art = f'<svg xmlns="http://www.w3.org/2000/svg" width="{comparison.WIDTH}" height="{comparison.HEIGHT}">'
	art += f'<g font-family="Atkinson Hyperlegible Next, sans-serif" fill="{comparison.INK}"'
	art += ' stroke-linecap="round" stroke-linejoin="round">'
	art += f'<text x="{left}" y="55" font-size="49" font-weight="700">Lattice walks on nine capsids</text>'
	art += f'<rect x="{right - 290}" y="18" width="290" height="48" rx="8" fill="{comparison.ACCENT}"/>'
	art += f'<text x="{right - 145}" y="51" text-anchor="middle" font-size="26" font-weight="700"'
	art += ' fill="white">2-fold edge midpoint</text>'
	art += f'<text x="{left}" y="87" font-size="26" fill="{comparison.MUTED}">'
	art += 'Read each walk from left to right. The inset shows the ideal steps.</text>'
	for x, letter, color in ((1030, 'h', comparison.H_COLOR), (1200, 'k', comparison.K_COLOR)):
		art += f'<path d="M{x} 79h35" stroke="{color}" stroke-width="5"/>'
		art += f'<text x="{x + 47}" y="87" font-size="25" fill="{color}" font-weight="700">{letter} steps</text>'
	art += site_marker(1385, 79, True, 1.35)
	art += '<text x="1405" y="87" font-size="25">5-fold vertex</text>'
	art += site_marker(1610, 79, False, 1.35)
	art += '<text x="1626" y="87" font-size="25">Intermediate site</text>'
	for y in range(top, bottom + 1, comparison.CELL_HEIGHT):
		art += f'<path d="M{left} {y}H{right}" stroke="{comparison.RULE}"/>'
	for x in range(left + comparison.CELL_WIDTH, right, comparison.CELL_WIDTH):
		art += f'<path d="M{x} {top}V{bottom}" stroke="{comparison.RULE}"/>'
	for index, (capsid, points) in enumerate(zip(capsid_catalog.COMPARISON, paths, strict=True)):
		x, y = comparison.tile_center(index)
		art += comparison.tile_labels(capsid, x + comparison.TILE_SIZE // 2 + 13, y)
		art += walk_overlay(points, capsid.h)
	art += f'<text x="{left}" y="1061" fill="{comparison.MUTED}" font-size="24">'
	art += 'Rice dwarf markers show P8 trimer junctions. STIV ends mark the turret bases.</text>'
	art += f'<text x="{right}" y="1061" fill="{comparison.MUTED}" font-size="24" text-anchor="end">'
	art += 'Independently scaled structures</text></g></svg>'
	return art


#============================================
def main() -> None:
	"""Publish one WebP after all the held frames and annotations have composited."""
	walks = json.loads(SOURCES.read_text())
	figure = PIL.Image.new('RGBA', (comparison.WIDTH, comparison.HEIGHT), 'white')
	paths = []
	for index, capsid in enumerate(capsid_catalog.COMPARISON):
		x, y = comparison.tile_center(index)
		half = comparison.TILE_SIZE // 2
		origin = x - half, y - half
		panel, points = tour_panel(capsid, walks[capsid.code])
		figure.alpha_composite(panel, origin)
		paths.append(tile_projection(points, origin))
	with tempfile.TemporaryDirectory(prefix='capsid_walks_', dir=capsids.OUT) as folder:
		work = pathlib.Path(folder)
		labels = work / 'labels.png'
		svg.render(annotation(paths), labels)
		with PIL.Image.open(labels) as overlay:
			figure.alpha_composite(overlay.convert('RGBA'))
		plate = work / DESTINATION.name
		figure.convert('RGB').save(plate, quality=90, method=6)
		plate.replace(DESTINATION)
	print(f'Wrote {DESTINATION.relative_to(native.ROOT)}')


if __name__ == '__main__':
	main()
