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
def clamp_ring(x: float, y: float, closed: float) -> str:
	"""Draw the authored beta ring, leaving a readable gate when it is open."""
	radius = 84
	gap = 70 * (1 - closed)
	visible = math.tau * radius - gap
	art = '<g>'
	art += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="none"'
	art += ' stroke="white" stroke-width="35"/>'
	art += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="none"'
	art += ' stroke="#71380a" stroke-width="27" stroke-linecap="round"'
	art += f' stroke-dasharray="{visible:.2f} {gap:.2f}" transform="rotate(-90 {x:.1f} {y:.1f})"/>'
	art += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="none"'
	art += ' stroke="#f5b52e" stroke-width="20" stroke-linecap="round"'
	art += f' stroke-dasharray="{visible:.2f} {gap:.2f}" transform="rotate(-90 {x:.1f} {y:.1f})"/>'
	art += '</g>'
	return art


#============================================
def growth_tip(t: float) -> float:
	"""Return the one daughter-strand 3-prime coordinate for this lesson."""
	return JUNCTION + 520 * rep.ease(t, 8.15, 11.85)


#============================================
def substrate_alpha(t: float) -> float:
	"""Crossfade one consistent leading-strand substrate between teaching views."""
	return 1 - rep.ease(t, 1.35, 1.8) + rep.ease(t, 6.05, 6.55)


#============================================
def leading_dna(t: float) -> str:
	"""Keep the primer junction fixed while its 3-prime DNA end advances rightward."""
	end = growth_tip(t)
	alpha = substrate_alpha(t)
	art = f'<g opacity="{alpha:.3f}">'
	art += syn.strand(LEFT, RIGHT, TEMPLATE_Y, syn.BLUE, 1)
	art += syn.strand(PRIMER_START, JUNCTION, DAUGHTER_Y, syn.RNA, -1)
	art += syn.strand(JUNCTION, end, DAUGHTER_Y, syn.DNA, -1)
	art += syn.end(LEFT - 30, TEMPLATE_Y + 11, 3, syn.BLUE[0])
	art += syn.end(RIGHT + 30, TEMPLATE_Y + 11, 5, syn.BLUE[0])
	art += syn.end(PRIMER_START - 28, DAUGHTER_Y + 12, 5, syn.RNA[0])
	art += syn.end(end + 29, DAUGHTER_Y + 12, 3, syn.DNA[0])
	if t < 6.6:
		art += rep.label('RNA primer', 358, 410, 28, syn.RNA[0])
	return art + '</g>'


#============================================
def context(t: float) -> str:
	"""Label only the substrate features that make the next protein action readable."""
	alpha = substrate_alpha(t)
	art = f'<g opacity="{alpha:.3f}">'
	art += rep.label('Leading-strand template', 640, 147, 34, syn.BLUE[0])
	art += rep.label('Fork ahead', 1081, 204, 26, syn.INK)
	art += syn.arrow(1017, 1150, 220, syn.INK)
	if t < 1.4:
		art += rep.label('free 3&#8242; end', JUNCTION + 46, 386, 27, syn.INK)
	return art + '</g>'


#============================================
def junction(x: float, y: float, closed: float) -> str:
	"""Draw a primed junction with a ring visibly threaded around the DNA."""
	art = clamp_ring(x, y, closed)
	# The template and RNA are intentionally the only daughter material during loading.
	art += syn.strand(x - 205, x + 182, y - 32, syn.BLUE, 1)
	art += syn.strand(x - 154, x, y + 32, syn.RNA, -1)
	# The right ring segment sits in front, making the strand path through the ring clear.
	art += '<g clip-path="url(#junction-ring-front)">' + clamp_ring(x, y, closed) + '</g>'
	return art


#============================================
def loading_closeup(t: float, protein: rep.Protein) -> str:
	"""Compare native loader states beside one deliberately simplified junction."""
	open_alpha = rep.ease(t, 1.8, 2.25) - rep.ease(t, 3.85, 4.5)
	closed_alpha = rep.ease(t, 3.65, 4.35) - rep.ease(t, 5.45, 5.95)
	panel_alpha = max(open_alpha, closed_alpha)
	close = rep.ease(t, 3.45, 5.0)
	art = ''
	if open_alpha:
		art += rep.place(protein('loader_open', 1), 340, 314, 1.42, opacity=open_alpha)
	if closed_alpha:
		art += rep.place(protein('loader_closed', 1), 340, 314, 1.42, opacity=closed_alpha)
	art += f'<g opacity="{panel_alpha:.3f}">'
	art += rep.label('Clamp loader', 340, 78, 36, '#183b73')
	art += rep.label('&#946; clamp', 932, 78, 36, '#934700')
	art += junction(932, 316, close)
	if close < .5:
		art += f'<g opacity="{1 - 2 * close:.3f}">'
		art += rep.label('open gate', 932, 450, 29, '#934700') + '</g>'
	if close >= .5:
		art += f'<g opacity="{2 * close - 1:.3f}">'
		art += rep.label('closes around primer', 932, 450, 27, '#934700') + '</g>'
	return art + '</g>'


#============================================
def elongation(t: float, protein: rep.Protein) -> str:
	"""Hand the same primer junction from beta to a moving Pol III complex."""
	end = growth_tip(t)
	clamp_alpha = rep.ease(t, 6.15, 6.65)
	polymerase_alpha = rep.ease(t, 7.2, 7.9)
	if polymerase_alpha == 1:
		clamp_alpha = 0
	art = ''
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
	art = leading_dna(t) + context(t)
	art += loading_closeup(t, protein) + elongation(t, protein)
	cues = [(0, 'A primer supplies a free 3&#8242; end.'),
		(2, 'The loader holds the beta clamp open.'),
		(3.6, 'The beta clamp closes around the primer.'),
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
	definitions = '<clipPath id="junction-ring-front"><rect x="932" y="214"'
	definitions += ' width="110" height="204"/></clipPath>'
	art = rep.document(body, 'Loading a beta clamp on the leading strand',
		'An E. coli clamp loader closes a beta clamp around a primed leading template. '
		'DNA polymerase III docks and extends the new strand toward the fork.', definitions)
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render the leading-strand teaching loop and two editable moments."""
	still = int(5.4 * rep.FPS)
	stills = {still: 'clamp_loaded.svg', 11 * rep.FPS: 'polymerase_extending.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'polymerase_extending.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
