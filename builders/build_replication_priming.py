#!/usr/bin/env python3
"""Protect a lagging-strand template and make one RNA primer."""

import math
import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn

OUT = native.ROOT / 'output/replication_priming'
SECONDS = 14
TEMPLATE_Y = 366
PRIMER_Y = 302
LEFT = 170
RIGHT = 1110
ACTIVE_X = 850
PHASE = 10


#============================================
def curve_y(x: float, height: float) -> float:
	"""Keep bases attached while the central template bends over SSB."""
	if x <= 480 or x >= 930:
		return TEMPLATE_Y
	if x <= 670:
		fraction = (x - 480) / 190
	else:
		fraction = (930 - x) / 260
	amount = fraction * fraction * (3 - 2 * fraction)
	result = TEMPLATE_Y + (height - TEMPLATE_Y) * amount
	return result


#============================================
def template_curve(height: float) -> str:
	"""Draw one uninterrupted template with its bases on one shared grid."""
	points = [(float(x), curve_y(x, height)) for x in range(LEFT, RIGHT + 1, 6)]
	coordinates = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
	bases = ''
	first = math.ceil((LEFT - PHASE) / 24)
	for index in range(first, math.floor((RIGHT - PHASE) / 24) + 1):
		x = PHASE + index * 24
		y = curve_y(x, height)
		bases += f'<path d="M{x:.1f} {y:.1f}v-32" stroke="{syn.TEAL[0]}"'
		bases += ' stroke-width="9" stroke-linecap="round"/>'
		bases += f'<path d="M{x:.1f} {y:.1f}v-32" stroke="{syn.TEAL[2]}"'
		bases += ' stroke-width="4" stroke-linecap="round"/>'
	art = bases
	art += f'<polyline points="{coordinates}" fill="none" stroke="{syn.TEAL[0]}"'
	art += ' stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<polyline points="{coordinates}" fill="none" stroke="{syn.TEAL[1]}"'
	art += ' stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<polyline points="{coordinates}" fill="none" stroke="{syn.TEAL[2]}"'
	art += ' stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
	art += ' transform="translate(0 -3)"/>'
	return art


#============================================
def template(height: float) -> str:
	"""Keep one unpaired lagging template continuous while SSB bends its middle."""
	art = template_curve(height)
	art += syn.end(LEFT - 23, TEMPLATE_Y + 10, 5, syn.TEAL[0])
	art += syn.end(RIGHT + 23, TEMPLATE_Y + 10, 3, syn.TEAL[0])
	art += rep.label('Lagging template', 342, 458, 29, syn.TEAL[0])
	art += syn.arrow(1022, 1102, 446, syn.INK)
	art += rep.label('Fork', 1150, 455, 28, syn.INK)
	return art


#============================================
def primer(length: float, opacity: float) -> str:
	"""Extend RNA leftward from the anchored primase active face."""
	if length <= 0:
		return ''
	left = ACTIVE_X - length
	art = f'<g opacity="{opacity:.3f}">'
	art += syn.strand(ACTIVE_X, left, PRIMER_Y, syn.RNA, 1, phase=PHASE)
	art += syn.end(ACTIVE_X + 22, PRIMER_Y - 20, 5, syn.RNA[0])
	art += syn.end(left - 22, PRIMER_Y - 20, 3, syn.RNA[0])
	art += syn.growth(left, PRIMER_Y, -1)
	art += '<path d="M992 270L' + f'{ACTIVE_X + 14} {PRIMER_Y - 11}" fill="none"'
	art += ' stroke="white" stroke-width="8" stroke-linecap="round"/>'
	art += '<path d="M992 270L' + f'{ACTIVE_X + 14} {PRIMER_Y - 11}" fill="none"'
	art += f' stroke="{syn.RNA[0]}" stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('RNA primer', 1030, 258, 27, syn.RNA[0])
	art += '</g>'
	return art


#============================================
def handoff(left: float, opacity: float) -> str:
	"""Call attention to the primer end that becomes the polymerase start site."""
	art = f'<g opacity="{opacity:.3f}">'
	path = 'M210 108H490L' + f'{left:.1f} 270'
	art += '<path d="' + path + '" fill="none"'
	art += ' stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>'
	art += '<path d="' + path + '" fill="none"'
	art += f' stroke="{syn.RNA[0]}" stroke-width="4" stroke-linecap="round"/>'
	art += rep.label('Free 3&#8242; end for Pol III', 264, 96, 33, syn.RNA[0])
	art += '</g>'
	return art


#============================================
def callout(text: str, x: float, y: float, target_x: float, target_y: float,
	color: str, opacity: float) -> str:
	"""Name one large protein from clear surrounding whitespace."""
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x:.1f} {y + 15:.1f}L{target_x:.1f} {target_y:.1f}"'
	art += ' stroke="white" stroke-width="9" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {y + 15:.1f}L{target_x:.1f} {target_y:.1f}"'
	art += f' stroke="{color}" stroke-width="3" stroke-linecap="round"/>'
	art += rep.label(text, x, y, 35, color) + '</g>'
	return art


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Stage SSB protection, primase capture, and one usable RNA primer."""
	ssb_land = rep.ease(t, .8, 2.45)
	ssb_leave = rep.ease(t, 4.35, 5.45)
	ssb_opacity = ssb_land * (1 - ssb_leave)
	primase_land = rep.ease(t, 4.7, 5.85)
	primer_length = 244 * rep.ease(t, 6.05, 8.85)
	primer_opacity = rep.ease(t, 5.9, 6.35)
	ready = rep.ease(t, 9.75, 10.2)
	primase_exit = rep.ease(t, 8.95, 9.75)
	height = TEMPLATE_Y - 108 * ssb_opacity
	art = '<g>'
	art += template(height)
	# The tetramer embraces the template at its bend rather than hovering above it.
	art += rep.place(protein('ssb', 1), 680, 282, 1.38, -8, ssb_opacity)
	art += f'<g clip-path="url(#ssb-template-grip)" opacity="{ssb_opacity:.3f}">'
	art += template_curve(height) + '</g>'
	art += callout('SSB', 405, 122, 590, 232, '#347726', ssb_opacity)
	# DnaG follows the growing three-prime end with its lower face on the primer.
	primase_x = ACTIVE_X - primer_length - 165 * primase_exit
	primase_y = PRIMER_Y
	primase_opacity = primase_land * (1 - primase_exit)
	art += rep.place(protein('primase', 1), primase_x, primase_y, 1.35, 0, primase_opacity)
	art += callout('Primase', 1035, 111, primase_x + 32, primase_y - 70,
		'#96345b', primase_opacity)
	art += primer(primer_length, primer_opacity)
	art += handoff(ACTIVE_X - primer_length, ready)
	cues = [(0, 'Helicase leaves a single-stranded template.'),
		(1.4, 'SSB protects the exposed template.'),
		(4.8, 'Primase binds the exposed template.'),
		(6.1, 'Primase builds an RNA primer 5&#8242; to 3&#8242;.'),
		(9.1, 'The primer offers Pol III a free 3&#8242; end.')]
	art += rep.caption(t, cues)
	art += '</g>'
	return art


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Render the scene then provide a transparent replay seam."""
	art = rep.replay(t, SECONDS, scene, protein)
	return art


#============================================
def document(body: str) -> str:
	"""Describe the observed proteins and schematic RNA in this standalone SVG."""
	return rep.document(body, 'Protecting a template and priming DNA replication',
		'SSB binds the exposed lagging-strand template. Primase then binds and builds '
		'a short RNA primer with a free three-prime end for DNA polymerase III.',
		'<clipPath id="ssb-template-grip"><rect x="520" y="128" width="330" '
		'height="300"/></clipPath>')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Write editable stills, a vector loop, and raster classroom media."""
	still = 172
	rep.build(binary, OUT, SECONDS, frame, document,
		{80: 'ssb_bound.svg', still: 'priming.svg', 210: 'primer.svg'}, 'priming.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
