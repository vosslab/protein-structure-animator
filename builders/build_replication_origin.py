#!/usr/bin/env python3
"""Show how E. coli opens oriC and loads two helicases."""

import math
import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep

OUT = native.ROOT / 'output/replication_origin'
SECONDS = 18
MID = 640
INK = '#183651'
GOLD = '#904500'
CORAL = '#a63434'


def bubble(width: float) -> str:
	"""Move two boundaries outwards, keeping paired turns outside each boundary."""
	blue, teal = [], []
	for x in range(64, 1265, 2):
		d = abs(x - MID) - width
		if d < 0:
			upper = rep.FORK_RADIUS + 74 * rep.ease(-d, 0, 110)
			lower = -upper
		else:
			phase = math.copysign(math.tau * d / rep.PITCH, x - MID)
			upper = rep.RADIUS * math.cos(phase + rep.GROOVE_ANGLE)
			lower = -rep.RADIUS * math.cos(phase - rep.GROOVE_ANGLE)
		blue.append((x, upper))
		teal.append((x, lower))
	left = MID - width
	return rep.strands(blue, teal, [(left - 4 * rep.PITCH, left, rep.PITCH),
		(MID + width, 1265, rep.PITCH)])


def initiator(t: float, protein: rep.Protein) -> str:
	"""Bring the DnaA oligomer onto the origin before the bubble expands."""
	land = rep.ease(t, .6, 2.7)
	x = 929 - 64 * land
	y = 168 + 104 * land
	art = f'<g opacity="{rep.ease(t, .6, 1.3):.3f}">'
	art += f'<g transform="translate({x:.1f} {y:.1f}) '
	art += f'rotate({22 * (1 - land):.2f}) scale({1.04 + .48 * land:.3f})">' + protein('3R8F', 1) + '</g>'
	art += f'<path d="M{x + 182:.1f} 111L{x + 48:.1f} {y - 44:.1f}" stroke="#285831" stroke-width="4"/>'
	art += rep.label('DnaA initiator', x + 199, 92, 39, '#21662f') + '</g>'
	return art


def ring(gap: float, front: bool) -> str:
	"""Draw the rear and front halves around a strand entering from above."""
	side = 1 if front else -1
	x, y = side * 43 * math.sin(gap), -58 * math.cos(gap)
	path = f'M{x:.2f} {y:.2f}A43 58 0 0 {int(front)} 0 58'
	art = '<g fill="none" stroke-linecap="round">'
	for color, size in (('#864400', 37), ('#ffaf14', 29), ('#ffdb60', 13)):
		art += f'<path d="{path}" stroke="{color}" stroke-width="{size}"/>'
	return art + '</g>'


def loading(t: float, protein: rep.Protein) -> str:
	"""Pair one registered helicase-loader motion with a strand-entry diagram."""
	# 6QEL already presents an open DnaB ring. The deposited endpoints are
	# interpolated only during the shared 8.1--10.0 second closure beat.
	closed = rep.ease(t, 8.1, 10.0)
	gap = 1.16 * (1 - closed)
	# The strand is fully inside the authored gate before either ring begins closing.
	thread = rep.ease(t, 6.5, 7.9)
	art = rep.label('DnaB helicase', 206, 69, 34, GOLD)
	art += rep.label('DnaC loader', 467, 69, 34, CORAL)
	art += rep.label('Strand entry', 956, 69, 35, INK)
	art += '<path d="M661 53V516" stroke="#9db2c3" stroke-width="3"/>'
	art += '<path d="M247 86L286 211M488 86L503 261" stroke="#637686" stroke-width="4"/>'
	art += rep.place(protein('helicase_load', progress=closed), 345, 320, 1.45)
	art += '<g transform="translate(919 340) scale(2.23)">'
	art += ring(gap, False)
	# Keep the template continuous through the central opening.
	y = -91 * (1 - thread)
	art += f'<g transform="translate(0 {y:.2f})" stroke-linecap="round">'
	for stroke, size, dy in zip(rep.TEAL, (15, 11, 3), (0, 0, -2)):
		art += f'<path d="M-89 {dy}H119" stroke="{stroke}" stroke-width="{size}"/>'
	art += '</g>'
	art += '<g transform="translate(69 0)">'
	for angle in (-46, 0, 46):
		art += f'<g transform="translate(-35 0) rotate({angle})">'
		art += '<ellipse cx="48" cy="0" rx="19" ry="23" fill="#f16b53"'
		art += ' stroke="#902f30" stroke-width="3"/>'
		art += '<ellipse cx="52" cy="-6" rx="8" ry="9" fill="#ffa388"/></g>'
	art += '</g>' + ring(gap, True) + '</g>'
	return art


def scene(t: float, protein: rep.Protein) -> str:
	advance = rep.ease(t, 12.25, 15.6)
	width = 222 * rep.ease(t, 2.9, 5.3) + 156 * advance
	zoom = rep.ease(t, 14.6, 16.8)
	# Each frame resolves either the overview proteins or the single close-up
	# protein, never an invisible remnant from the other stage.
	if 5.6 <= t < 10.95:
		art = loading(t, protein)
	else:
		art = f'<g transform="translate(640 {290 - 35 * zoom:.1f}) scale({1 + .35 * zoom:.4f})'
		art += f' translate({-640 - 320 * zoom:.2f} -290)">'
		art += bubble(width)
		if t < 5.6:
			art += f'<g opacity="{1 - rep.ease(t, .8, 1.65):.3f}">'
			art += '<path d="M388 207v-25h570v25" fill="none" stroke="#355675" stroke-width="5"/>'
			art += rep.label('Origin of replication', MID, 150, 36, INK) + '</g>'
			art += initiator(t, protein)
		if t >= 10.95:
			release = rep.ease(t, 11.45, 12.25)
			x = width - 114 + 38 * advance
			y = rep.FORK_RADIUS + 74 * rep.ease(width - x, 0, 110)
			for direction in (-1, 1):
				angle = 180 if direction < 0 else 0
				art += f'<g transform="translate({MID + direction * x:.1f} '
				art += f'{rep.CY + direction * y:.1f}) rotate({angle})">'
				art += '<g transform="scale(.87)">' + protein('loaded_motor', 1)
				art += rep.place(protein('bound_loader', 1), 4 * release, 34 * release,
					1, 12 * release, 1 - release) + '</g>'
				art += '</g>'
		if t > 11.5:
			alpha = rep.ease(t, 12.25, 12.75) - rep.ease(t, 14.6, 15.3)
			art += f'<g opacity="{alpha:.3f}">'
			for sign in (-1, 1):
				art += f'<path transform="translate({MID + sign * (width - 164):.1f} 290) scale({sign} 1)"'
				art += ' d="M-55 0H55M36 -17L55 0 36 17" fill="none" stroke="#284967"'
				art += ' stroke-linecap="round" stroke-width="8"/>'
			art += '</g>'
		art += '</g>'
	if zoom:
		art += f'<g opacity="{zoom:.3f}">' + rep.label('Right-hand fork', 790, 82, 36, INK) + '</g>'
	captions = [(0, 'Where does copying begin in E. coli?'),
		(1.6, 'DnaA initiators bind at the origin.'),
		(3.6, 'DnaA opens a short AT-rich stretch.'),
		(5.6, 'DnaC holds the DnaB ring open.'),
		(6.65, 'One strand enters the ring.'),
		(8.1, 'DnaB closes around the strand.'),
		(10.95, 'DnaC releases a helicase on each strand.'),
		(12.3, 'Two helicases move apart, enlarging the bubble.'),
		(15, 'What happens to the DNA ahead of this fork?')]
	caption = next(line for start, line in reversed(captions) if t >= start)
	return art + rep.label(caption, MID, 606, 42, '#152d45')


def frame(t: float, protein: rep.Protein) -> str:
	return rep.replay(t, SECONDS, scene, protein)


def document(body: str) -> str:
	art = rep.document(body, 'Opening the E. coli replication origin',
		'DnaA initiators open a bubble. A deposited 6QEL-to-6QEM endpoint interpolation '
		'illustrates DnaC-assisted DnaB closure; it is not a measured pathway or timing. '
		'The adjacent strand-entry gate and its timing are authored schematic staging.')
	return art


def build(binary: pathlib.Path) -> None:
	still = 10 * rep.FPS
	stills = {7 * rep.FPS: 'loading_open.svg', still: 'loading.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'loading.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
