#!/usr/bin/env python3
"""Show human topoisomerase I nick, controlled swivel, and resealing."""

import math
import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep

OUT = native.ROOT / 'output/replication_top1'
SECONDS = 18
LEFT, RIGHT = 92, 1188
DNA_Y = 260
RADIUS = 48
HELD_X = 375
FREE_X = 431
NICK_X = (HELD_X + FREE_X) / 2
TYR723_CA_X, TYR723_CA_Y = 386.25, 187.25
HELIX_START, HELIX_END = 520, RIGHT
PRE_RELAXATION_TURNS = 4
INK = '#152d45'
ORCHID = '#6b3c87'
BASE_X = (*range(95, 360, 24), HELD_X, FREE_X, *range(455, RIGHT - 10, 24))


#============================================
def nick_is_open(t: float) -> bool:
	"""Return whether the covalent Top1 intermediate is visibly held."""
	open_nick = 3.5 <= t < 13.6
	return open_nick


#============================================
def swivel_amount(t: float) -> float:
	"""Return the one controlled downstream rotation while Top1 remains bound."""
	amount = rep.ease(t, 6.2, 11.6)
	return amount


#============================================
def downstream_phase(t: float, x: float) -> float:
	"""Return a four-to-three-turn phase whose far end stays fixed."""
	fraction = (x - HELIX_START) / (HELIX_END - HELIX_START)
	amount = swivel_amount(t)
	phase = math.tau * (amount + (PRE_RELAXATION_TURNS - amount) * fraction)
	return phase


#============================================
def free_end_y(t: float) -> float:
	"""Project the free 5-prime end rotating around the fixed blue contact."""
	theta = math.tau * swivel_amount(t)
	y = DNA_Y + RADIUS - 2 * RADIUS * math.cos(theta)
	return y


#============================================
def helix_coordinates(t: float, x: float) -> tuple[float, float]:
	"""Return teal and blue rails for the phase-controlled downstream duplex."""
	phase = downstream_phase(t, x)
	teal_y = DNA_Y - RADIUS * math.cos(phase)
	blue_y = DNA_Y + RADIUS * math.cos(phase)
	coordinates = teal_y, blue_y
	return coordinates


#============================================
def backbone_points(t: float) -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
	"""Return the continuous blue rail and the single nicked teal rail geometry."""
	blue = []
	teal = []
	# Exact endpoints keep the 3-prime phosphate, free OH, and helix join physical.
	x_coordinates = sorted(set(range(LEFT, RIGHT + 1, 3)) | {
		HELD_X, FREE_X, HELIX_START, HELIX_END, RIGHT, *BASE_X})
	for x in x_coordinates:
		if x < FREE_X:
			blue_y = DNA_Y + RADIUS
			teal_y = DNA_Y - RADIUS
		elif x < HELIX_START:
			fraction = (x - FREE_X) / (HELIX_START - FREE_X)
			blend = rep.ease(fraction, 0, 1)
			helical_teal, helical_blue = helix_coordinates(t, HELIX_START)
			blue_y = DNA_Y + RADIUS + blend * (helical_blue - DNA_Y - RADIUS)
			teal_y = free_end_y(t) + blend * (helical_teal - free_end_y(t))
		else:
			teal_y, blue_y = helix_coordinates(t, x)
		blue.append((x, blue_y))
		teal.append((x, teal_y))
	coordinates = blue, teal
	return coordinates


#============================================
def polyline(points: list[tuple[float, float]], palette: tuple[str, str, str],
	*, foreground: bool = False) -> str:
	"""Draw one editable DNA rail with square caps and a narrow highlight."""
	coordinates = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
	dark, color, light = palette
	edge_points = points[4:-4] if foreground else points
	fill_points = points[2:-2] if foreground else points
	edge = ' '.join(f'{x:.1f},{y:.1f}' for x, y in edge_points)
	fill = ' '.join(f'{x:.1f},{y:.1f}' for x, y in fill_points)
	art = f'<polyline points="{edge}" fill="none" stroke="{dark}" stroke-width="27"'
	art += ' stroke-linejoin="round" stroke-linecap="butt"/>'
	art += f'<polyline points="{fill}" fill="none" stroke="{color}" stroke-width="20"'
	art += ' stroke-linejoin="round" stroke-linecap="butt"/>'
	art += f'<polyline points="{coordinates}" fill="none" stroke="{light}" stroke-width="4"'
	art += ' stroke-linejoin="round" stroke-linecap="butt" transform="translate(0 -4)"/>'
	return art


#============================================
def foreground_blue_arcs(t: float, blue: list[tuple[float, float]]) -> str:
	"""Repaint blue where its descending three-quarter turn is nearest."""
	art = ''
	amount = swivel_amount(t)
	turns = PRE_RELAXATION_TURNS - amount
	for turn in range(PRE_RELAXATION_TURNS + 1):
		fraction = (turn + .75 - amount) / turns
		center = HELIX_START + fraction * (HELIX_END - HELIX_START)
		arc = [point for point in blue if abs(point[0] - center) < 30]
		if turn == 0 and .60 < amount < .90:
			arc = [point for point in blue if FREE_X - 18 <= point[0] < center + 30]
		if arc:
			art += polyline(arc, rep.BLUE, foreground=True)
	return art


#============================================
def dna(t: float) -> str:
	"""Draw all base rungs, an unbroken blue rail, and only one teal nick."""
	blue, teal = backbone_points(t)
	blue_by_x = dict(blue)
	teal_by_x = dict(teal)
	if nick_is_open(t):
		art = '<g aria-label="paired DNA with a single upper-strand nick">'
	else:
		art = '<g aria-label="paired DNA with an intact upper strand">'
	# Each rung owns a sampled backbone coordinate and never spans the nick gap.
	for x in BASE_X:
		upper = teal_by_x[x]
		lower = blue_by_x[x]
		art += f'<path d="M{x} {upper:.1f}V{lower:.1f}" stroke="#f0d26a" stroke-width="8"'
		art += ' stroke-linecap="round"/>'
		art += f'<path d="M{x} {upper + 5:.1f}V{lower - 5:.1f}" stroke="#fff4b0" stroke-width="2"'
		art += ' stroke-linecap="round"/>'
	art += polyline(blue, rep.BLUE)
	if nick_is_open(t):
		left_teal = [point for point in teal if point[0] <= HELD_X]
		right_teal = [point for point in teal if point[0] >= FREE_X]
		art += polyline(left_teal, rep.TEAL) + polyline(right_teal, rep.TEAL)
		art += foreground_blue_arcs(t, blue)
	else:
		art += polyline(teal, rep.TEAL) + foreground_blue_arcs(t, blue)
	return art + '</g>'


#============================================
def nick_target(t: float) -> str:
	"""Mark the still-intact teal backbone where Top1 will make its nick."""
	if not 2.55 <= t < 3.5:
		return ''
	visible = rep.ease(t, 2.55, 3.5)
	art = f'<g opacity="{visible:.3f}" aria-label="Top1 nick target">'
	art += f'<circle cx="{NICK_X:.1f}" cy="{DNA_Y - RADIUS:.1f}" r="21" fill="none"'
	art += ' stroke="white" stroke-width="8"/>'
	art += f'<circle cx="{NICK_X:.1f}" cy="{DNA_Y - RADIUS:.1f}" r="21" fill="none"'
	art += ' stroke="#f3b64d" stroke-width="4"/>'
	return art + '</g>'


#============================================
def active_site_hold() -> str:
	"""Make the Tyr723 hold legible over the deposited protein and DNA."""
	art = '<g aria-label="Tyr723 active-site hold at the 3-prime phosphate">'
	# This is an authored connector from the deposited Tyr723 C-alpha projection.
	art += f'<path d="M{TYR723_CA_X:.2f} {TYR723_CA_Y:.2f}L{HELD_X} 212" fill="none"'
	art += ' stroke="white" stroke-width="7" stroke-linecap="round"/>'
	art += f'<path d="M{TYR723_CA_X:.2f} {TYR723_CA_Y:.2f}L{HELD_X} 212" fill="none"'
	art += f' stroke="{ORCHID}" stroke-width="3" stroke-linecap="round"/>'
	art += f'<circle cx="{TYR723_CA_X:.2f}" cy="{TYR723_CA_Y:.2f}" r="4" fill="white"'
	art += f' stroke="{ORCHID}" stroke-width="2"/>'
	art += f'<circle cx="{HELD_X}" cy="212" r="18" fill="white" opacity=".94"/>'
	art += f'<circle cx="{HELD_X}" cy="212" r="14" fill="{ORCHID}" stroke="white" stroke-width="3"/>'
	art += f'<circle cx="{HELD_X}" cy="212" r="8" fill="#f3b64d" stroke="{INK}" stroke-width="2"/>'
	return art + '</g>'


#============================================
def nick_annotation(t: float) -> str:
	"""Anchor the held 3-prime phosphate and free 5-prime OH at the actual gap."""
	if not nick_is_open(t):
		return ''
	art = '<g aria-label="single physical nick held by Top1">'
	art += f'<path d="M{NICK_X:.1f} 155L{NICK_X:.1f} 188" fill="none" stroke="white" stroke-width="10"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="M{NICK_X:.1f} 155L{NICK_X:.1f} 188" fill="none" stroke="{INK}" stroke-width="3"'
	art += ' stroke-linecap="round"/>'
	art += rep.label('Nick', NICK_X, 144, 26, INK)
	art += active_site_hold()
	art += f'<circle cx="{FREE_X}" cy="{free_end_y(t):.1f}" r="10" fill="white"'
	art += ' stroke="#01534f" stroke-width="4"/>'
	art += f'<path d="M240 382L{HELD_X - 11} 226" fill="none" stroke="white" stroke-width="10"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="M240 382L{HELD_X - 11} 226" fill="none" stroke="{ORCHID}" stroke-width="3"'
	art += ' stroke-linecap="round"/>'
	art += rep.label('Tyr723 holds 3&#8242; phosphate', 245, 412, 25, ORCHID)
	art += f'<path d="M548 382L{FREE_X + 6} {free_end_y(t) + 12:.1f}" fill="none" stroke="white"'
	art += ' stroke-width="10" stroke-linecap="round"/>'
	art += f'<path d="M548 382L{FREE_X + 6} {free_end_y(t) + 12:.1f}" fill="none" stroke="#01534f"'
	art += ' stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('5&#8242; OH', 550, 412, 25, '#01534f')
	return art + '</g>'


#============================================
def swivel_inset(t: float) -> str:
	"""Show one literal end-on rotation of the free teal OH around fixed blue DNA."""
	visible = rep.ease(t, 3.5, 4.0) * (1 - rep.ease(t, 13.3, 13.6))
	if visible == 0:
		return ''
	theta = math.tau * swivel_amount(t) - math.pi / 2
	inset_x, inset_y = 1025, 455
	dot_x = inset_x + 50 * math.cos(theta)
	dot_y = inset_y + 50 * math.sin(theta)
	art = f'<g opacity="{visible:.3f}" aria-label="end-on swivel inset">'
	art += f'<circle cx="{inset_x}" cy="{inset_y}" r="60" fill="#fffdf6" stroke="#b9a9c3" stroke-width="4"/>'
	art += f'<circle cx="{inset_x}" cy="{inset_y}" r="11" fill="#288cdb" stroke="#113e77" stroke-width="4"/>'
	art += f'<path d="M{inset_x} {inset_y}L{dot_x:.1f} {dot_y:.1f}" stroke="#12b5a3" stroke-width="10"'
	art += ' stroke-linecap="round"/>'
	art += f'<circle cx="{dot_x:.1f}" cy="{dot_y:.1f}" r="10" fill="#12b5a3"'
	art += ' stroke="#01534f" stroke-width="4"/>'
	# A compact clockwise arrow at a fixed radius leaves the End view label clear.
	art += '<path d="M978.1 399.1A73 73 0 0 1 1084.8 496.9" fill="none" stroke="#7d3374"'
	art += ' stroke-width="4" stroke-linecap="round"/>'
	art += '<path d="M1084.8 496.9l2.0 -13.2l9.8 6.9" fill="none" stroke="#7d3374" stroke-width="4"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	art += rep.label('End view', inset_x, 545, 25, '#7d3374')
	return art + '</g>'


#============================================
def turn_ruler(t: float) -> str:
	"""Keep the downstream turn loss visible without a numeric counter."""
	amount = swivel_amount(t)
	turns = PRE_RELAXATION_TURNS - amount
	pitch = (HELIX_END - HELIX_START) / turns
	color = '#2a6b60' if amount == 1 else '#375273'
	if t <= 6.2:
		label = '4 turns'
	elif amount < 1:
		label = 'Turns spread out'
	else:
		label = '3 turns'
	art = '<g aria-label="downstream DNA turn ruler">'
	art += f'<path d="M{HELIX_START} 166V145H{HELIX_END}V166" fill="none"'
	art += f' stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
	for index in range(1, PRE_RELAXATION_TURNS):
		x = HELIX_END - pitch * index
		y_end = 145 + 16 * min(1, (x - HELIX_START) / 36)
		if index == PRE_RELAXATION_TURNS - 1:
			art += f'<path d="M{x:.1f} 145V{y_end:.1f}" fill="none" stroke="white"'
			art += ' stroke-width="10" stroke-linecap="round"/>'
		art += f'<path d="M{x:.1f} 145V{y_end:.1f}" fill="none" stroke="{color}"'
		art += ' stroke-width="4" stroke-linecap="round"/>'
	art += rep.label(label, (HELIX_START + HELIX_END) / 2, 130, 29, color)
	return art + '</g>'


#============================================
def cap_progress(t: float) -> float:
	"""Return the authored Top1 cap opening while its catalytic lobe stays fixed."""
	if t < 3.25:
		progress = 1 - rep.ease(t, 1.8, 3.25)
	else:
		progress = rep.ease(t, 15.0, 16.2)
	return progress


#============================================
def protein_layer(t: float, protein: rep.Protein) -> str:
	"""Close an authored Top1 cap around DNA, then reopen it for release."""
	arrival = rep.ease(t, 1.1, 2.0)
	departure = rep.ease(t, 15.8, 16.85)
	opacity = arrival * (1 - departure)
	if opacity == 0:
		return ''
	protein_x = 260 + (HELD_X - 260) * arrival
	art = f'<g opacity="{opacity:.3f}" aria-label="native human Top1 structure 1A31">'
	# The deposited Tyr723 pivot is fixed at the held phosphate after the approach.
	art += rep.place(protein('top1', progress=cap_progress(t)), protein_x, DNA_Y - RADIUS, 1.02)
	return art + '</g>'


#============================================
def polarity() -> str:
	"""Keep the upper teal strand direction readable without a long banner."""
	art = rep.label('5&#8242;', 130, 185, 25, '#01534f')
	art += rep.label('3&#8242;', 1160, 185, 25, '#01534f')
	return art


#============================================
def sealed_hint(t: float) -> str:
	"""Mark the restored teal junction after direct resealing."""
	visible = rep.ease(t, 13.6, 14.2)
	if visible == 0:
		return ''
	art = f'<g opacity="{visible:.3f}">'
	art += f'<path d="M{NICK_X:.1f} 155L{NICK_X:.1f} 198" fill="none" stroke="white" stroke-width="9"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="M{NICK_X:.1f} 155L{NICK_X:.1f} 198" fill="none" stroke="#285d35" stroke-width="3"'
	art += ' stroke-linecap="round"/>'
	art += rep.label('Sealed', NICK_X, 144, 24, '#285d35')
	return art + '</g>'


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Stage one nick, one controlled swivel, and direct type IB resealing."""
	art = rep.label('Human topoisomerase I (type IB)', 640, 55, 39, INK)
	art += protein_layer(t, protein) + dna(t) + nick_target(t) + polarity() + nick_annotation(t)
	art += swivel_inset(t) + sealed_hint(t)
	cues = [(0, 'Both DNA strands are intact. The helix is overwound.'),
		(1.2, 'Top1 closes around the DNA.'),
		(3.5, 'Top1 nicks only the teal backbone.'),
		(6.2, 'The free end swivels around the intact blue strand.'),
		(11.7, 'The DNA relaxes by one turn.'),
		(13.6, 'Top1 reseals the teal backbone.'),
		(16.3, 'Top1 releases the resealed DNA.')]
	art += rep.caption(t, cues)
	art += turn_ruler(t)
	return art


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Fade through the replay seam without reversing the DNA mechanism."""
	art = rep.replay(t, SECONDS, scene, protein)
	return art


#============================================
def document(body: str) -> str:
	"""Describe the native protein and schematic mechanism without claiming kinetics."""
	art = rep.document(body, 'Human topoisomerase I (type IB)',
		'Human Top1 is shown as a native 1A31 projection behind schematic paired DNA. '
		'An authored hinge opens its cap (chain A residues 215 through 433) while the '
		'catalytic lobe stays fixed. '
		'The illustration stages one teal-strand nick, Tyr723-linked 3-prime phosphate, '
		'controlled rotation of the free 5-prime OH around a continuous blue backbone, and '
		'direct resealing. A downstream ruler shows four turns spreading to three. '
		'The rotation is authored staging, not measured kinetics.')
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render the three requested editable stills for the standalone type IB companion."""
	stills = {5 * rep.FPS: 'nick.svg', 9 * rep.FPS: 'swivel.svg',
		15 * rep.FPS: 'resealed.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'nick.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
