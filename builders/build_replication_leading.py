#!/usr/bin/env python3
"""Load a beta clamp and extend the leading strand with E. coli Pol III."""

import math
import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn

OUT = native.ROOT / 'output/replication_leading'
SECONDS = 14
TEMPLATE_Y = 258
DAUGHTER_Y = 322
LEFT, RIGHT = 94, 1180
PRIMER_START, JUNCTION = 238, 490


#============================================
def clamp_half(path: str, dark: str, light: str) -> str:
	"""Draw one editable clamp half with a classroom-scale edge and highlight."""
	art = '<g fill="none" stroke-linecap="round">'
	art += f'<path d="{path}" stroke="white" stroke-width="39"/>'
	art += f'<path d="{path}" stroke="{dark}" stroke-width="30"/>'
	art += f'<path d="{path}" stroke="{light}" stroke-width="20"/>'
	return art + '</g>'


#============================================
def clamp_gate(x: float, y: float, closed: float) -> tuple[str, str]:
	"""Return the gold back half and orange foreground half of the clamp gate."""
	radius = 110
	# The endpoints start 45 degrees to either side of the top opening and meet at
	# one bottom hinge.  They converge at the top when the authored gate closes.
	angle = math.radians(45 * (1 - closed))
	left_x = x - radius * math.sin(angle)
	left_y = y - radius * math.cos(angle)
	right_x = x + radius * math.sin(angle)
	right_y = y - radius * math.cos(angle)
	hinge_y = y + radius
	left_path = f'M{left_x:.1f} {left_y:.1f}A{radius} {radius} 0 0 0 {x:.1f} {hinge_y:.1f}'
	right_path = f'M{x:.1f} {hinge_y:.1f}A{radius} {radius} 0 0 0 {right_x:.1f} {right_y:.1f}'
	back = clamp_half(left_path, '#7a5a05', '#f4ca3f')
	front = clamp_half(right_path, '#a64010', '#f07b32')
	return back, front


#============================================
def growth_tip(t: float) -> float:
	"""Return the one daughter-strand 3-prime coordinate for this lesson."""
	return JUNCTION + 520 * rep.ease(t, 8.15, 11.85)


#============================================
def leading_dna(t: float) -> str:
	"""Keep the primer junction fixed while its 3-prime DNA end advances rightward."""
	end = growth_tip(t)
	art = '<g>'
	art += syn.strand(LEFT, RIGHT, TEMPLATE_Y, syn.BLUE, 1)
	art += syn.strand(PRIMER_START, JUNCTION, DAUGHTER_Y, syn.RNA, -1)
	art += syn.strand(JUNCTION, end, DAUGHTER_Y, syn.DNA, -1)
	art += syn.end(LEFT - 30, TEMPLATE_Y + 11, 3, syn.BLUE[0])
	art += syn.end(RIGHT + 30, TEMPLATE_Y + 11, 5, syn.BLUE[0])
	art += syn.end(PRIMER_START - 28, DAUGHTER_Y + 12, 5, syn.RNA[0])
	art += syn.end(end + 29, DAUGHTER_Y + 12, 3, syn.DNA[0])
	if t < 1.8:
		art += rep.label('RNA primer', 358, 410, 28, syn.RNA[0])
	return art + '</g>'


#============================================
def context(t: float) -> str:
	"""Label only the substrate features that make the next protein action readable."""
	art = '<g>'
	art += rep.label('Leading-strand template', 640, 147, 34, syn.BLUE[0])
	art += rep.label('Fork ahead', 1081, 204, 26, syn.INK)
	art += syn.arrow(1017, 1150, 220, syn.INK)
	if t < 1.4:
		art += rep.label('free 3&#8242; end', JUNCTION + 46, 386, 27, syn.INK)
	return art + '</g>'


#============================================
def junction(x: float, y: float, closed: float, entry: float) -> str:
	"""Move a primed junction through the explicitly layered clamp halves."""
	back, front = clamp_gate(x, y, closed)
	art = back
	blue_y = y - 35 - 138 * (1 - entry)
	rna_y = blue_y + 64
	art += syn.strand(x - 188, x + 188, blue_y, syn.BLUE, 1)
	art += syn.strand(x - 142, x + 6, rna_y, syn.RNA, -1)
	art += front
	return art


#============================================
def loading_closeup(t: float, protein: rep.Protein) -> str:
	"""Pair one registered clamp-loader motion with an authored threading gate."""
	# 8VAL is already open. The deposited endpoint interpolation and drawn gate
	# close together from 3.3 to 5.0 seconds, then hold before the handoff cut.
	close = rep.ease(t, 3.3, 5.0)
	entry = rep.ease(t, 2.05, 3.20)
	art = rep.place(protein('clamp_load', progress=close), 325, 305, 1.30)
	art += rep.label('Clamp loader', 325, 74, 36, '#183b73')
	art += rep.label('&#946; clamp gate', 932, 74, 36, '#934700')
	art += junction(932, 316, close, entry)
	if t < 3.3:
		art += rep.label('Open', 932, 497, 42, '#934700')
	elif t < 5.0:
		art += rep.label('Closing', 932, 497, 42, '#934700')
	else:
		art += rep.label('Closed', 932, 497, 42, '#934700')
	return art


#============================================
def elongation(t: float, protein: rep.Protein) -> str:
	"""Hand the same primer junction from beta to a moving Pol III complex."""
	end = growth_tip(t)
	art = ''
	clamp_alpha = 1 if 6.05 <= t < 7.9 else 0
	polymerase_alpha = rep.ease(t, 7.2, 7.9)
	if polymerase_alpha == 1:
		clamp_alpha = 0
	if clamp_alpha:
		art += rep.place(protein('clamp', 1), JUNCTION, DAUGHTER_Y, 1.02,
			opacity=clamp_alpha)
	if polymerase_alpha:
		# It shares the beta-clamp camera and pivot, then tracks the growing end.
		art += rep.place(protein('pol3', 1), end, DAUGHTER_Y, 1.02,
			opacity=polymerase_alpha)
		art += f'<g opacity="{polymerase_alpha:.3f}">'
		art += rep.label('DNA polymerase III', end - 36, 87, 36, '#176b5f') + '</g>'
	if t > 8.5 and end > JUNCTION + 128:
		art += syn.growth(end, DAUGHTER_Y)
		art += syn.arrow(JUNCTION + 45, end - 28, 485, syn.DNA[0])
		art += rep.label('new leading-strand DNA', (JUNCTION + end) / 2, 529, 29, syn.DNA[0])
	return art


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Stage clamp loading, the Pol III handoff, and processive synthesis."""
	if 1.8 <= t < 6.05:
		art = loading_closeup(t, protein)
	else:
		art = leading_dna(t) + context(t) + elongation(t, protein)
	cues = [(0, 'A primer supplies a free 3&#8242; end.'),
		(1.8, 'The loader guides primed DNA into the open clamp.'),
		(3.3, 'The beta clamp closes around the DNA.'),
		(6.05, 'The loader leaves the clamp on the DNA.'),
		(7.2, 'Pol III docks at the clamp.'),
		(8.4, 'Pol III extends DNA from 5&#8242; to 3&#8242;.')]
	return art + rep.caption(t, cues)


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Supply one loop frame with a transparent replay seam."""
	art = rep.replay(t, SECONDS, scene, protein)
	return art


#============================================
def document(body: str) -> str:
	"""Build the accessible fixed-size SVG document for this clip."""
	art = rep.document(body, 'Loading a beta clamp on the leading strand',
		'An 8VAL-to-8VAQ deposited endpoint interpolation illustrates clamp-loader closure. '
		'It is not a measured pathway or timing. The adjacent two-arc gate, threaded primer, '
		'and timing are authored schematic staging. DNA polymerase III then docks and extends '
		'the new strand toward the fork.')
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render the leading-strand teaching loop and two editable moments."""
	still = int(5.4 * rep.FPS)
	stills = {int(2.7 * rep.FPS): 'clamp_open.svg', still: 'clamp_loaded.svg',
		11 * rep.FPS: 'polymerase_extending.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'clamp_loaded.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
