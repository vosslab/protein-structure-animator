#!/usr/bin/env python3
"""Show fork convergence and Topo IV separating two daughter chromosomes."""

import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn

OUT = native.ROOT / 'output/replication_termination'
SECONDS = 16


#============================================
def paint(path: str, palette: tuple[str, str, str], width: float = 16) -> str:
	"""Paint one high-contrast DNA rail with the shared classroom line hierarchy."""
	dark, main, light = palette
	art = f'<path d="{path}" fill="none" stroke="{dark}" stroke-width="{width + 7:.1f}"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{main}" stroke-width="{width:.1f}"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{light}" stroke-width="3"'
	art += ' stroke-linecap="round" stroke-linejoin="round" transform="translate(0 -3)"/>'
	return art


#============================================
def oval(cx: float, cy: float, rx: float, ry: float) -> str:
	"""Return a closed ellipse path so each daughter chromosome has an editable contour."""
	path = f'M{cx - rx:.1f} {cy:.1f}a{rx:.1f} {ry:.1f} 0 1 0 {2 * rx:.1f} 0'
	path += f'a{rx:.1f} {ry:.1f} 0 1 0 {-2 * rx:.1f} 0'
	return path


#============================================
def chromosome(cx: float, cy: float, old: tuple[str, str, str], opacity: float = 1) -> str:
	"""Draw one equal-size daughter duplex as two closely spaced complete rails."""
	outer = oval(cx, cy, 225, 166)
	inner = oval(cx, cy, 215, 156)
	art = f'<g opacity="{opacity:.3f}">' + paint(outer, old, 13)
	art += paint(inner, syn.DNA, 13) + '</g>'
	return art


#============================================
def linked_chromosomes(t: float, flipped: bool) -> str:
	"""Draw one Hopf link with the upper and lower crossing ownership made explicit."""
	# Hold the changed crossing first, then separate rings within the canvas margins.
	spread = 185 * rep.ease(t, 12.45, 14.0) if flipped else 0
	blue_x, teal_x = 495 - spread, 785 + spread
	art = '<g>' + chromosome(blue_x, 300, syn.BLUE)
	art += chromosome(teal_x, 300, syn.TEAL)
	# Before passage blue crosses over only at the top. Teal remains visibly over at the bottom.
	if flipped:
		art += '<g clip-path="url(#top-crossing)">' + chromosome(teal_x, 300, syn.TEAL)
		art += '</g>'
	else:
		art += '<g clip-path="url(#top-crossing)">' + chromosome(blue_x, 300, syn.BLUE)
		art += '</g>'
	art += '</g>'
	return art


#============================================
def convergence(t: float, protein: rep.Protein) -> str:
	"""Make two loaded forks turn one shrinking parental duplex into two Y forks."""
	progress = rep.ease(t, .1, 2.25)
	left, right = 320 + 270 * progress, 960 - 270 * progress
	art = f'<g opacity="{1 - rep.ease(t, 2.3, 2.6):.3f}">'
	# The central paired parental DNA shrinks while the two fork Y shapes leave
	# two daughter duplexes visible on each flank.
	art += syn.strand(left, right, 268, syn.BLUE, 1, phase=72)
	art += syn.strand(left, right, 332, syn.TEAL, -1, phase=72)
	for x, direction in ((left, -1), (right, 1)):
		outer = 95 if direction < 0 else 1185
		join = x + direction * 64
		flat_end = join - direction * 16
		# The upper daughter contains blue parental material and new indigo DNA.
		blue = f'M{flat_end:.1f} 168C{x + direction * 28:.1f} 168 {x:.1f} 236 {x:.1f} 268'
		indigo_top = f'M{flat_end:.1f} 232C{x + direction * 25:.1f} 232 {x:.1f} 256 {x:.1f} 284'
		# The lower daughter contains new indigo DNA and teal parental material.
		indigo_low = f'M{flat_end:.1f} 368C{x + direction * 25:.1f} 368 {x:.1f} 344 {x:.1f} 316'
		teal = f'M{flat_end:.1f} 432C{x + direction * 28:.1f} 432 {x:.1f} 364 {x:.1f} 332'
		art += syn.strand(outer, flat_end, 168, syn.BLUE, 1, phase=72)
		art += syn.strand(outer, flat_end, 232, syn.DNA, -1, phase=72)
		art += syn.strand(outer, flat_end, 368, syn.DNA, 1, phase=72)
		art += syn.strand(outer, flat_end, 432, syn.TEAL, -1, phase=72)
		art += paint(blue, syn.BLUE, 15) + paint(indigo_top, syn.DNA, 15)
		art += paint(indigo_low, syn.DNA, 15) + paint(teal, syn.TEAL, 15)
	# DnaB tracks the lagging template at each fork and the motion arrows point inward.
	art += rep.place(protein('4ESV', 1), left, 332, .56, 0, 1)
	art += rep.place(protein('4ESV', 1), right, 268, .56, 180, 1)
	art += syn.arrow(410, 500, 505, '#934700') + syn.arrow(870, 780, 505, '#934700')
	art += rep.label('Helicases approach the last paired DNA.', 640, 82, 36, syn.INK)
	art += '</g>'
	return art


#============================================
def gate_duplex(gap: float) -> str:
	"""Show a gate whose protein jaws move with its two DNA ends."""
	left = 930 - gap / 2
	right = 930 + gap / 2
	art = syn.strand(705, left, 266, syn.BLUE, 1, phase=690)
	art += syn.strand(705, left, 330, syn.DNA, -1, phase=690)
	art += syn.strand(right, 1155, 266, syn.BLUE, 1, phase=690)
	art += syn.strand(right, 1155, 330, syn.DNA, -1, phase=690)
	# These two U-shapes remain in contact with the gate ends during opening and closure.
	for x, direction in ((left, -1), (right, 1)):
		outer = x + direction * 36
		path = f'M{outer:.1f} 242Q{x:.1f} 298 {outer:.1f} 354'
		art += f'<path d="{path}" fill="none" stroke="white" stroke-width="28"'
		art += ' stroke-linecap="round"/>'
		art += f'<path d="{path}" fill="none" stroke="#b180dc" stroke-width="19"'
		art += ' stroke-linecap="round"/>'
	return art


#============================================
def transport_duplex(progress: float, opacity: float) -> str:
	"""Draw a literal end-on transported duplex descending through the opened gate."""
	y = 195 + 230 * progress
	art = f'<g opacity="{opacity:.3f}" transform="translate(930 {y:.1f})">'
	art += '<circle r="39" fill="white" stroke="#174f4a" stroke-width="7"/>'
	art += '<path d="M-25 -15A30 30 0 0 1 25 -15A30 30 0 0 1 25 15" fill="none"'
	art += ' stroke="#12b5a3" stroke-width="11" stroke-linecap="round"/>'
	art += '<path d="M25 15A30 30 0 0 1 -25 15A30 30 0 0 1 -25 -15" fill="none"'
	art += ' stroke="#8e5ac2" stroke-width="11" stroke-linecap="round"/>'
	art += '<path d="M0 -22V22" stroke="#f5b52e" stroke-width="7" stroke-linecap="round"/>'
	return art + '</g>'


#============================================
def gate_scene(t: float, protein: rep.Protein, opacity: float) -> str:
	"""Stage the local gate, transport and resealing as one ordered teaching event."""
	arrival = rep.ease(t, 4.8, 6.0)
	open_gate = rep.ease(t, 6.45, 8.05) - rep.ease(t, 10.25, 11.15)
	transport = rep.ease(t, 8.0, 10.0)
	art = '<g opacity="' + f'{opacity:.3f}' + '">'
	art += rep.label('Topo IV holds one DNA gate.', 315, 80, 34, '#6d267f')
	art += rep.label('Gate and intact duplex', 930, 80, 31, syn.INK)
	art += syn.strand(85, 535, 266, syn.BLUE, 1, phase=85)
	art += syn.strand(85, 535, 330, syn.DNA, -1, phase=85)
	art += gate_duplex(104 * open_gate)
	transport_alpha = rep.ease(t, 7.7, 8.25)
	art += transport_duplex(transport, transport_alpha)
	if transport_alpha:
		art += rep.label('Intact duplex, end on', 930, 136, 27, '#286e69')
		arrow = 'M1210 220V425m-11 -18l11 18l11 -18'
		art += f'<path d="{arrow}" fill="none" stroke="white" stroke-width="10"'
		art += ' stroke-linecap="round"/>'
		art += f'<path d="{arrow}" fill="none" stroke="#286e69" stroke-width="4"'
		art += ' stroke-linecap="round"/>'
	# The deposited protein remains the dominant view of the captured local gate.
	protein_art = protein('topo4', 1)
	art += rep.place(protein_art, 315, 300 - 95 * (1 - arrival), 1.20,
		0, arrival)
	art += '</g>'
	return art


#============================================
def separated(t: float) -> str:
	"""Hold the changed crossing, then separate the intact daughter chromosomes."""
	alpha = rep.ease(t, 11.55, 11.9)
	art = f'<g opacity="{alpha:.3f}">' + linked_chromosomes(t, True)
	if t < 12.45:
		art += rep.label('Can now separate', 640, 82, 34, '#286e69')
	else:
		art += rep.label('Two unlinked daughter chromosomes', 640, 82, 36, syn.INK)
	return art + '</g>'


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Sequence convergence, a linked state, local strand passage and product separation."""
	art = ''
	if t < 2.6:
		art += convergence(t, protein)
	if 2.6 < t < 4.8:
		linked_alpha = rep.ease(t, 2.6, 3.0) * (1 - rep.ease(t, 4.5, 4.8))
		art += f'<g opacity="{linked_alpha:.3f}">'
		art += linked_chromosomes(t, False)
		art += rep.label('Linked daughter chromosomes', 640, 74, 38, syn.INK) + '</g>'
	if 4.8 < t < 11.55:
		gate_alpha = rep.ease(t, 4.8, 5.1) * (1 - rep.ease(t, 11.2, 11.55))
		art += gate_scene(t, protein, gate_alpha)
	if t > 10.8:
		art += separated(t)
	cues = [(0, 'Two replication forks finish copying the chromosome.'),
		(2.5, 'The closed daughter chromosomes can remain linked.'),
		(4.9, 'Topo IV captures one crossing between duplexes.'),
		(6.7, 'Topo IV opens one DNA gate.'),
		(8.2, 'An intact duplex passes through the open gate.'),
		(10.4, 'Topo IV reseals the gate.'),
		(12.0, 'The changed crossing lets the daughters separate.')]
	art += rep.caption(t, cues)
	return art


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Give the clip a transparent replay seam that cannot imply reverse DNA motion."""
	art = rep.replay(t, SECONDS, scene, protein)
	return art


#============================================
def document(body: str) -> str:
	"""Provide a self-contained accessible SVG document for the termination animation."""
	definitions = '<clipPath id="top-crossing"><rect x="565" y="128" width="150" height="92"/>'
	definitions += '</clipPath>'
	art = rep.document(body, 'Separating bacterial daughter chromosomes with Topo IV',
		'Two forks converge. A structural Topo IV view frames a drawn strand-passage gate. '
		'One intact daughter duplex passes through, the gate reseals and the two closed '
		'chromosomes separate.', definitions)
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render editable teaching moments and all deliverable formats for the final clip."""
	stills = {74: 'linked.svg', 9 * rep.FPS: 'strand_passage.svg',
		14 * rep.FPS: 'separated.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'strand_passage.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
