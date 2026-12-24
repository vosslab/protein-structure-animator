#!/usr/bin/env python3
"""Show fork convergence and Topo IV separating two daughter chromosomes."""

import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn
import protein_animator.type_ii_gate as type_ii_gate

OUT = native.ROOT / 'output/replication_termination'
SECONDS = 16

GATE_PHASE_CUES = {
	'sites_lit': 'Topo IV captures one crossing between duplexes.',
	'backbones_cut': 'Topo IV cuts both DNA backbones.',
	'gate_opening': 'Topo IV opens one DNA gate.',
	'duplex_passage': 'An intact duplex passes through the open gate.',
	'gate_closing': 'Topo IV closes the DNA gate.',
	'backbones_resealed': 'Topo IV reseals both DNA backbones.',
}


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
	art = '<g>'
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
def gate_elapsed(t: float) -> float:
	"""Map the local Topo IV panel into the shared eight-second gate lesson."""
	# Landing completes before cleavage, passage is centered at nine seconds,
	# and the resealed gate holds before the chromosome view returns.
	if t <= 9.0:
		elapsed = max(0, t - 4.7)
	else:
		elapsed = min(6.6, 4.3 + (t - 9.0) * 2.3 / 1.8)
	return elapsed


#============================================
def gate_scene(t: float, protein: rep.Protein, values: type_ii_gate.GateState) -> str:
	"""Stage the local gate, transport and resealing as one ordered teaching event."""
	protein_alpha = rep.ease(t, 4.8, 5.2)
	art = '<g>'
	art += rep.label('Topo IV holds one DNA gate.', 315, 80, 34, '#6d267f')
	art += rep.label('Gate and intact duplex', 930, 80, 31, syn.INK)
	# A closed gate holds one continuous captured duplex behind the deposited protein.
	# Opening alone separates the inner ends while retaining their shared base phase.
	if values.gate_open == 0:
		art += syn.strand(85, 545, 266, syn.BLUE, 1, phase=85)
		art += syn.strand(85, 545, 330, syn.DNA, -1, phase=85)
	else:
		left_end = 315 - 50 * values.gate_open
		right_start = 315 + 50 * values.gate_open
		art += syn.strand(85, left_end, 266, syn.BLUE, 1, phase=85)
		art += syn.strand(85, left_end, 330, syn.DNA, -1, phase=85)
		art += syn.strand(right_start, 545, 266, syn.BLUE, 1, phase=85)
		art += syn.strand(right_start, 545, 330, syn.DNA, -1, phase=85)
	# The shared gate keeps every base mark as its staggered backbone breaks open.
	art += '<g transform="translate(926 300) scale(.46) translate(-640 -310)">'
	art += type_ii_gate.drawing(values, rep.BLUE, syn.DNA, rep.TEAL, syn.DNA, show_ends=False)
	art += '</g>'
	# Reveal the direction before passage, then retain it through the whole transport.
	transport_cue_alpha = rep.ease(values.opening, .5, 1)
	transport_cue_alpha *= 1 - rep.ease(values.resealing, .5, 1)
	if transport_cue_alpha > 0:
		art += f'<g opacity="{transport_cue_alpha:.3f}">'
		art += rep.label('Intact duplex, end on', 930, 136, 27, '#286e69')
		arrow = 'M1225 220V425m-11 -18l11 18l11 -18'
		art += f'<path d="{arrow}" fill="none" stroke="white" stroke-width="10"'
		art += ' stroke-linecap="round"/>'
		art += f'<path d="{arrow}" fill="none" stroke="#286e69" stroke-width="4"'
		art += ' stroke-linecap="round"/>'
		art += '</g>'
	# The deposited protein remains the dominant view of the captured local gate.
	protein_art = protein('topo4_gate', progress=values.gate_open)
	art += rep.place(protein_art, 315, 280 - 20 * (1 - protein_alpha), 1.24,
		0, protein_alpha)
	art += '</g>'
	return art


#============================================
def separated(t: float) -> str:
	"""Hold the changed crossing, then separate the intact daughter chromosomes."""
	art = '<g>' + linked_chromosomes(t, True)
	if t < 12.45:
		art += rep.label('Can now separate', 640, 82, 34, '#286e69')
	else:
		art += rep.label('Two unlinked daughter chromosomes', 640, 82, 36, syn.INK)
	return art + '</g>'


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Sequence convergence, a linked state, local strand passage and product separation."""
	# Use cuts for the four teaching scenes so each topology claim is visible by itself.
	if t < 2.4:
		art = convergence(t, protein)
		cues = [(0, 'Two replication forks finish copying the chromosome.')]
	elif t < 4.8:
		art = '<g>'
		art += linked_chromosomes(t, False)
		art += rep.label('Linked daughter chromosomes', 640, 74, 38, syn.INK) + '</g>'
		cues = [(0, 'Two replication forks finish copying the chromosome.'),
			(2.4, 'The closed daughter chromosomes can remain linked.')]
	elif t < 11.4:
		# Gate state is valid only while the local panel is on screen.
		values = type_ii_gate.state(gate_elapsed(t))
		art = gate_scene(t, protein, values)
		cues = [(0, 'Two replication forks finish copying the chromosome.'),
			(2.4, 'The closed daughter chromosomes can remain linked.'),
			(4.8, GATE_PHASE_CUES[values.phase])]
	else:
		art = separated(t)
		cues = [(0, 'Two replication forks finish copying the chromosome.'),
			(2.4, 'The closed daughter chromosomes can remain linked.'),
			(10.8, GATE_PHASE_CUES['backbones_resealed'])]
		if t >= 12.0:
			cues.append((12.0, 'The changed crossing lets the daughters separate.'))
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
		'Two forks converge. Deposited Topo IV C-alpha chains use an authored rigid-hinge '
		'opening synchronized to authored DNA gate timing. One intact daughter duplex passes '
		'through, the gate reseals, and the two closed chromosomes separate.', definitions)
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render editable teaching moments and all deliverable formats for the final clip."""
	stills = {74: 'linked.svg', 9 * rep.FPS: 'strand_passage.svg',
		14 * rep.FPS: 'separated.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'strand_passage.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
