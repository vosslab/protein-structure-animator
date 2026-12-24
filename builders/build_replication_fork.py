#!/usr/bin/env python3
"""Open a bacterial replication fork with two native Rust protein SVGs."""

import collections.abc
import functools
import json
import math
import pathlib

import protein_animator.cli
import protein_animator.delivery as delivery
import protein_animator.native as native
import protein_animator.structures as structures
import protein_animator.svg as svg

FPS = 20
COUNT = 14 * FPS
OUT = native.ROOT / 'output/replication_fork'
START, PITCH = 280, 182
GATE = START + 4 * PITCH
CY, RADIUS = 290, 46
BLUE = ('#113e77', '#288cdb', '#93dbff')
TEAL = ('#01534f', '#12b5a3', '#8df1db')
Protein = collections.abc.Callable[[str, float], str]


def ease(x: float, start: float, end: float) -> float:
	u = min(1, max(0, (x - start) / (end - start)))
	amount = u * u * (3 - 2 * u)
	return amount


def fork_geometry(t: float) -> tuple[float, float]:
	"""Show one continuous advance as gyrase relieves strain on the paired DNA."""
	unwound = 2 * ease(t, 2.8, 12.8)
	fork = START + PITCH * unwound
	# First the turns accumulate ahead. Then relief catches up with unwinding.
	turns = 4 - unwound * ease(t, 6.6, 10.4)
	pitch = (GATE - fork) / turns
	return fork, pitch


def height(x: float, fork: float, pitch: float, opening: float = 1) -> float:
	"""Signed offset of the blue strand above the axis, in SVG units."""
	if x < fork:
		separation = ease(fork - x - (1 - opening) * PITCH, 0, 166)
		return RADIUS + 90 * separation
	near = math.cos(math.tau * (x - fork) / pitch)
	far = math.cos(math.tau * (x - GATE) / PITCH)
	# Join the turning and anchored sections smoothly under the gyrase core.
	weight = ease(x, GATE - 22, GATE)
	offset = RADIUS * (near * (1 - weight) + far * weight)
	return offset


def ribbon(points: list[tuple[int, float]], sign: int, overlap: bool = False) -> str:
	"""Outline a single strand with a narrow highlight on its upper edge."""
	ink, color, light = BLUE if sign == 1 else TEAL
	coords = [f'{x},{CY - sign * y:.1f}' for x, y in points]
	# At crossings the highlight extends past the outline, hiding the two joins.
	edge = ' '.join(coords[4:-4] if overlap else coords)
	fill = ' '.join(coords[2:-2] if overlap else coords)
	art = f'<polyline points="{edge}" stroke="{ink}" stroke-width="25"/>'
	art += f'<polyline points="{fill}" stroke="{color}" stroke-width="19"/>'
	art += f'<polyline points="{" ".join(coords)}" stroke="{light}"'
	art += ' stroke-width="4" transform="translate(0 -4)"/>'
	return art


def dna(fork: float, pitch: float, opening: float) -> str:
	"""A right-handed helix. Blue crosses in front on each descending half turn."""
	points = [(x, height(x, fork, pitch, opening)) for x in range(90, 1191, 2)]
	art = '<g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="11">'
	for x, offset in points[5::9]:
		# Base halves stay attached to their respective strands as the fork opens.
		span = min(RADIUS - 3, offset)
		for sign, color in ((1, '#76bce9'), (-1, '#59ccbc')):
			y = CY - sign * offset
			art += f'<path d="M{x} {y:.1f}v{sign * span:.1f}" stroke="{color}"/>'
	art += ribbon(points, -1) + ribbon(points, 1)
	# Redraw the nearer teal arcs using exactly the same points as the continuous path.
	art += '<g stroke-linecap="butt">'
	for start, end, spacing in ((fork, GATE, pitch), (GATE, 1190, PITCH)):
		middle = start + .75 * spacing
		while middle < end:
			arc = [(x, y) for x, y in points if abs(x - middle) < spacing / 6]
			art += ribbon(arc, -1, overlap=True)
			middle += spacing
	art += '</g></g>'
	return art


def enzyme(binary: pathlib.Path, code: str, tilt: float) -> str:
	"""Use the deposited DNA to orient each protein around its own binding site."""
	if code == '4ESV':
		# One DnaB hexamer. The pivot lies in the pore around author strand V.
		colors = [[1, .59, .10], [1, .79, .22], [.96, .49, .07],
			[1, .71, .12], [1, .56, .05], [1, .85, .29]]
		origin = [101.41, 54.46, 90.75]
		rotation = [-44.86 - 44 * tilt, 8.47 - 8.5 * tilt, -82.53 - 7.5 * tilt]
		scale, radius = 1.47, 3.7
	else:
		# Gyrase cleavage core. Center on the central DNA sugars of 6RKS.
		colors = [[.61, .40, .87], [.82, .65, 1], [.69, .50, .98], [.48, .31, .85]]
		origin = [158.24, 158.39, 151.97]
		rotation = [166 - 9 * tilt, 60 + 29.63 * tilt, -101.17]
		scale, radius = 1.95, 4.35
	rules = []
	for chain, color in zip('ABCDEF', colors):
		selector = {'chain': {'id': chain}, 'kind': 'polymer', 'atom_name': 'CA'}
		rules.append({'selector': selector, 'color': color, 'radius': radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	scene = {'width': 520, 'height': 520, 'assembly': '1', 'orientation': rotation,
		'framing': {'scale': scale}, 'fog': {'front': 1, 'back': .85}, 'atom_rules': rules}
	art = svg.protein(binary, structures.original(code), OUT / f'{code}.json', origin, scene)
	return art


def label(text: str, x: float, y: float, size: int, color: str) -> str:
	art = f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}"'
	art += f' stroke="white" stroke-width="6" paint-order="stroke">{text}</text>'
	return art


def illustration(t: float, protein: Protein) -> str:
	fork, pitch = fork_geometry(t)
	opening = ease(t, .2, 1.8)
	art = dna(fork, pitch, opening)
	for x, upper, lower in ((49, 3, 5), (1231, 5, 3)):
		offset = height(90, fork, pitch, opening) if x == 49 else RADIUS
		art += label(f'{upper}&#8242;', x, CY - offset + 11, 34, BLUE[0])
		art += label(f'{lower}&#8242;', x, CY + offset + 11, 34, TEAL[0])
	# Follow the distance between two consecutive blue crests.
	if t > 2.4:
		alpha = ease(t, 2.4, 2.9)
		ink = '#a33d26' if t < 7.8 else '#6335a3'
		art += f'<g opacity="{alpha:.3f}">'
		# The dashed end marks the original pitch as the bracket narrows.
		art += f'<path d="M{fork:.1f} 187h{PITCH}v26" stroke="#637a92"'
		art += ' fill="none" stroke-width="4" stroke-dasharray="7 6"/>'
		bracket = f'<path d="M{fork:.1f} 213v-26h{pitch:.1f}v26" fill="none" stroke-linecap="round"'
		art += bracket + ' stroke="white" stroke-width="9"/>'
		art += bracket + f' stroke="{ink}" stroke-width="4"/>'
		art += label('One turn', fork + pitch / 2, 166, 30, ink) + '</g>'
	if t > 6:
		alpha = ease(t, 6, 6.5)
		art += f'<g transform="translate({fork - 235:.1f} 300)" opacity="{alpha:.3f}">'
		art += label('Fork direction', 0, -19, 28, '#294965')
		arrow = '<path d="M-56 0h112m-16 -15l16 15 -16 15" fill="none" stroke-linecap="round"'
		art += arrow + ' stroke="white" stroke-width="12"/>'
		art += arrow + ' stroke="#294965" stroke-width="6"/></g>'
	if t > 1.1:
		land = ease(t, 1.1, 2.8)
		x = fork - 83 - 118 * (1 - land)
		y = CY + height(fork - 83, fork, pitch) + 164 * (1 - land)
		art += f'<g opacity="{ease(t, 1.1, 1.6):.3f}">'
		art += f'<g transform="translate({x:.1f} {y:.1f}) scale({.44 + .56 * land:.3f})">'
		art += protein('4ESV', ease(t, 1.8, 2.8)) + '</g></g>'
		art += f'<g opacity="{ease(t, 2.4, 2.8):.3f}">'
		art += label('Helicase', x, 545, 34, '#934700') + '</g>'
	if t > .9:
		land = ease(t, .9, 2.7)
		x = GATE + 84 * (1 - land)
		y = CY + 9 - 163 * (1 - land)
		art += f'<g opacity="{ease(t, .9, 1.5):.3f}">'
		art += f'<g transform="translate({x:.1f} {y:.1f}) scale({.58 + .42 * land:.3f})">'
		art += protein('6RKS', land) + '</g></g>'
		art += f'<g opacity="{ease(t, 2.35, 2.75):.3f}">'
		art += label('Topoisomerase', x, 96, 34, '#6335a3') + '</g>'
	captions = [(0, 'DNA opens at the origin.'),
		(2, 'Helicase encircles one strand. Topoisomerase binds ahead.'),
		(4.9, 'Helicase unwinds DNA. Twist builds ahead.'),
		(7.8, 'Topoisomerase relieves the extra twist.'),
		(10.6, 'Relieving the strain keeps the fork moving.')]
	caption = next(line for start, line in reversed(captions) if t >= start)
	art += label(caption, 640, 608, 40, '#152d45')
	return art


def document(art: str) -> str:
	scene = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"'
	scene += ' width="1280" height="640"'
	scene += ' viewBox="0 0 1280 640" font-family="Atkinson Hyperlegible Next, sans-serif"'
	scene += ' text-anchor="middle" font-weight="bold" stroke-linejoin="round">'
	scene += '<title>Opening one bacterial DNA replication fork</title>'
	scene += art + '</svg>'
	return scene


def frame(t: float, protein: Protein) -> str:
	# Fade out between plays so two captions never overlap or imply reverse motion.
	if t > 13.1:
		opacity = ease(abs(t - 13.525), 0, .425)
		t = 13.1 if t < 13.525 else 0
		scene = f'<g opacity="{opacity:.3f}">' + illustration(t, protein) + '</g>'
	else:
		scene = illustration(t, protein)
	return scene


def vector_loop(protein: Protein) -> str:
	"""Reuse each native pose. At 10 fps the standalone SVG stays under 20 MiB."""
	poses = []

	@functools.cache
	def reference(code: str, tilt: float) -> str:
		name = f'pose{len(poses)}'
		poses.append(protein(code, tilt).replace('p' + code, name))
		return f'<use xlink:href="#{name}"/>'

	frames = [frame(i / FPS, reference) for i in range(0, COUNT, 2)]
	animation = document(svg.loop(poses, frames, COUNT // FPS, 8 * FPS // 2))
	return animation


def build(binary: pathlib.Path) -> None:
	frames = OUT / 'frames'
	frames.mkdir(parents=True, exist_ok=True)
	# Each enzyme holds the same pose as it moves along the DNA.
	protein = functools.cache(functools.partial(enzyme, binary))
	renderer = native.sha256(binary)
	for i in range(COUNT):
		scene = document(frame(i / FPS, protein))
		if i == 8 * FPS:
			(OUT / 'fork.svg').write_text(scene)
		svg.render(scene, frames / f'frame_{i:03d}.png')
	(OUT / 'animation.svg').write_text(vector_loop(protein))
	if native.sha256(binary) != renderer:
		raise ValueError('SVG renderer changed during rendering. Repeat with a stable file.')
	delivery.encode(frames, COUNT, FPS)
	sources = {code: native.sha256(structures.original(code)) for code in ('4ESV', '6RKS')}
	record = {'sources': sources, 'renderer': renderer, 'frames': COUNT, 'fps': FPS,
		'size': [1280, 640]}
	(OUT / 'render.json').write_text(json.dumps(record, indent=2) + '\n')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
