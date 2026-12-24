#!/usr/bin/env python3
"""Open a bacterial replication fork with two native Rust protein SVGs."""

import math
import pathlib

import protein_animator.cli
import protein_animator.gyrase as gyrase
import protein_animator.native as native
import protein_animator.replication as rep

OUT = native.ROOT / 'output/replication_fork'
START = 90
GATE = START + 5 * rep.PITCH
CONTACT = 2.5
BOUND = 7.5
FORK_VIEW_SECONDS = 8
CLOSEUP_SECONDS = 8
RESUME = FORK_VIEW_SECONDS + CLOSEUP_SECONDS
CHAPTER_SECONDS = 22
OVERVIEW_END = 12.8
RELIEF_END = 20.5
BREAK_STILL_TIME = 2.1
PASSAGE_STILL_TIME = 4.3
RESEALED_STILL_TIME = 7.1
RIGHT_POLARITY_X = 1231
RIGHT_POLARITY_RIGHT_EXTENT = 24
RIGHT_POLARITY_SAFE_INSET = 4
RIGHT_POLARITY_FULL_MARGIN = 24


def overview_time(t: float) -> float:
	"""Map the public chapter clock onto the fork-overview clock."""
	if t <= FORK_VIEW_SECONDS:
		return t
	if t < RESUME:
		return FORK_VIEW_SECONDS
	return min(OVERVIEW_END, t - CLOSEUP_SECONDS)


def unwound_turns(t: float) -> float:
	"""Return the three turns opened by DnaB on the overview clock."""
	return 3 * rep.ease(overview_time(t), CONTACT, OVERVIEW_END)


def fork_geometry(t: float) -> tuple[float, float]:
	"""Fill, hold, then relieve the twist stored ahead of the fork."""
	unwound = unwound_turns(t)
	fork = START + rep.PITCH * unwound
	# Hold the overview's stored turns during the cutaway, then release them after passage.
	stored_turns = unwound_turns(min(t, FORK_VIEW_SECONDS))
	pitch = rep.PITCH * (1 - stored_turns / 5 * (1 - rep.ease(t, RESUME, RELIEF_END)))
	return fork, pitch


def offsets(x: float, fork: float, pitch: float) -> tuple[float, float]:
	"""Project two backbones offset around a cylinder, in units above the axis."""
	if x < fork:
		separation = rep.FORK_RADIUS + 90 * rep.ease(fork - x, 0, 166)
		return separation, -separation
	near = math.tau * (x - fork) / pitch
	far = math.tau * (x - GATE) / rep.PITCH
	# Blend projected coordinates under the core, avoiding a phase jump on release.
	weight = rep.ease(x, GATE - 22, GATE)
	def project(angle: float) -> float:
		return rep.RADIUS * ((1 - weight) * math.cos(near + angle) + weight * math.cos(far + angle))
	return project(rep.GROOVE_ANGLE), -project(-rep.GROOVE_ANGLE)


def right_polarity_opacity(pan: float, camera_scale: float) -> float:
	"""Fade the right polarity labels before their outlined text reaches the edge."""
	# A 34-unit centered outlined label reaches about 24 units past its anchor.
	right_edge = pan + camera_scale * (RIGHT_POLARITY_X + RIGHT_POLARITY_RIGHT_EXTENT)
	right_margin = rep.WIDTH - right_edge
	return rep.ease(right_margin, RIGHT_POLARITY_SAFE_INSET, RIGHT_POLARITY_FULL_MARGIN)


def dna(fork: float, pitch: float, binding: float) -> str:
	"""A right-handed helix. Blue crosses in front on each descending half turn."""
	# Taper the schematic duplex into the cutaway as the core docks.
	blue, teal = [], []
	for x in range(START, GATE + rep.PITCH + 1, 2):
		taper = 1 - .58 * binding * (1 - rep.ease(abs(x - GATE), 75, 150))
		upper, lower = offsets(x, fork, pitch)
		blue.append((x, upper * taper))
		teal.append((x, lower * taper))
	return rep.strands(blue, teal, [(fork, GATE, pitch), (GATE, GATE + rep.PITCH, rep.PITCH)])


def clamp(key: str, cut: float) -> str:
	"""Open two windows around a central bridge over the paired strands."""
	h = 26 * cut
	art = f'<clipPath id="{key}"><path d="M-165 -165H165V{-10 - h:.2f}'
	art += f'H44q-12 0 -12 {h:.2f}t12 {h:.2f}H165V165H-165'
	art += f'V{h - 10:.2f}H-44q12 0 12 {-h:.2f}t-12 {-h:.2f}H-165Z"/></clipPath>'
	return art


def illustration(t: float, protein: rep.Protein) -> str:
	fork, pitch = fork_geometry(t)
	overview = overview_time(t)
	binding = rep.ease(overview, 6, BOUND)
	# Track the helicase, then widen the view before the second enzyme binds.
	focus = rep.ease(overview, 1, CONTACT) - rep.ease(overview, 4.4, 7)
	pan = 119 * (rep.ease(overview, .75, CONTACT) - rep.ease(overview, 3.8, 8.1))
	camera_scale = 1 + .12 * focus
	art = f'<g transform="translate({pan:.2f} {-14 - 70 * focus:.2f}) scale({camera_scale:.4f})">'
	art += dna(fork, pitch, binding)
	for x, upper, lower in ((49, 3, 5), (RIGHT_POLARITY_X, 5, 3)):
		offset = offsets(START, fork, pitch)[0] if x == 49 else rep.FORK_RADIUS
		# The left labels follow the existing helicase framing; the right pair needs edge-aware fading.
		polarity_opacity = 1 - rep.ease(pan, 1, 31) if x == 49 else right_polarity_opacity(
			pan, camera_scale)
		art += f'<g opacity="{polarity_opacity:.3f}">'
		art += rep.label(f'{upper}&#8242;', x, rep.CY - offset + 11, 34, rep.BLUE[0])
		# Hide the polarity marker while helicase covers this end.
		visible = 1 - rep.ease(overview, 1.4, 1.8) + rep.ease(overview, 6, 6.5) if x == 49 else 1
		art += f'<g opacity="{visible:.3f}">'
		art += rep.label(f'{lower}&#8242;', x, rep.CY + offset + 11, 34, rep.TEAL[0]) + '</g></g>'
	# Mark the gaps between the two front-facing backbones at the helix axis.
	if overview < CONTACT:
		art += f'<g opacity="{1 - rep.ease(overview, 1.65, 2.3):.3f}">'
		minor = rep.PITCH * (.5 - rep.GROOVE_ANGLE / math.pi)
		for name, turns, width in (('Major', 2.5, rep.PITCH - minor), ('Minor', 4, minor)):
			x = START + turns * rep.PITCH
			half = width / 2 - 17
			art += rep.label(name + ' groove', x, 160, 32, '#294965')
			path = f'M{x} 178V{rep.CY}m{-half:.1f} 0h{2 * half:.1f}'
			path += f'M{x - half:.1f} 282v16M{x + half:.1f} 282v16'
			art += f'<path d="{path}" stroke="white" stroke-width="9" fill="none"/>'
			art += f'<path d="{path}" stroke="#294965" stroke-width="4" fill="none"/>'
		art += '</g>'
	# Follow the distance between successive pairs at the same phase.
	if overview > CONTACT:
		alpha = rep.ease(overview, CONTACT, 3)
		ink = '#a33d26' if overview < BOUND else '#6335a3'
		art += f'<g opacity="{alpha:.3f}">'
		# The dashed end marks the original pitch as the bracket narrows.
		art += f'<path d="M{fork:.1f} 187h{rep.PITCH}v26" stroke="#637a92"'
		art += ' fill="none" stroke-width="4" stroke-dasharray="7 6"/>'
		bracket = f'<path d="M{fork:.1f} 213v-26h{pitch:.1f}v26" fill="none" stroke-linecap="round"'
		art += bracket + ' stroke="white" stroke-width="9"/>'
		art += bracket + f' stroke="{ink}" stroke-width="4"/>'
		art += rep.label('One turn', fork + pitch / 2, 166, 30, ink) + '</g>'
	if overview > 7.6:
		alpha = rep.ease(overview, 7.6, 8.2)
		art += f'<g transform="translate({fork - 236:.1f} 300)" opacity="{alpha:.3f}">'
		art += rep.label('Fork direction', 0, -19, 28, '#294965')
		arrow = '<path d="M-56 0h112m-16 -15l16 15 -16 15" fill="none" stroke-linecap="round"'
		art += arrow + ' stroke="white" stroke-width="12"/>'
		art += arrow + ' stroke="#294965" stroke-width="6"/></g>'
	# The origin is offscreen. DnaB reaches the first visible pair before advancing.
	if overview > .9:
		land = rep.ease(overview, .9, CONTACT)
		x = fork - 86 * rep.ease(fork - START, 0, 146)
		y = rep.CY - offsets(x, fork, pitch)[1] + 83 * (1 - land)
		scale = .92 + .25 * land - .21 * (1 - rep.ease(overview, 4.1, 5.9))
		art += f'<g opacity="{rep.ease(overview, .9, 1.4):.3f}">'
		art += f'<g transform="translate({x:.1f} {y:.1f}) scale({scale:.3f})">'
		art += protein('4ESV', rep.ease(overview, 1.5, CONTACT)) + '</g></g>'
		# The excluded blue strand passes outside the motor, in front of its rim.
		if overview < 5.9:
			edge = int(fork + pitch * .45)
			blue = [(i, offsets(i, fork, pitch)[0]) for i in range(START, edge, 2)]
			art += '<g fill="none" stroke-linecap="round">'
			art += rep.ribbon(blue, rep.BLUE, join_end=True) + '</g>'
		art += f'<g opacity="{rep.ease(overview, 1.8, CONTACT):.3f}">'
		art += rep.label('Helicase', x, 565 - 25 * focus, 38, '#934700') + '</g>'
	if overview > 6:
		land = binding
		y = rep.CY + 14 - 126 * (1 - land)
		art += f'<g opacity="{rep.ease(overview, 6, 6.5):.3f}">'
		art += f'<g transform="translate({GATE} {y:.1f}) scale({.94 + .46 * land:.3f})">'
		# Reveal the duplex only once the intact core has landed.
		cut = rep.ease(overview, BOUND, 8)
		if 0 < cut < 1:
			key = f'clamp{round(t * rep.FPS)}'
			art += clamp(key, cut)
		else:
			key = 'bound' if cut else 'whole'
		art += f'<g clip-path="url(#{key})">' + protein('6RKS', land) + '</g></g></g>'
		art += f'<g opacity="{rep.ease(overview, 7, BOUND):.3f}">'
		art += rep.label('DNA gyrase', GATE, 65, 38, '#6335a3') + '</g>'
	art += '</g>'
	captions = [(0, 'Ahead of the fork, the two strands are paired.'),
		(CONTACT, 'Helicase pulls the two strands apart.'),
		(4.4, 'As helicase advances, the turns crowd together.'),
		(6.4, 'Gyrase binds the overwound DNA ahead.'),
		(RESUME, 'The extra twist eases as helicase advances.')]
	caption = next(line for start, line in reversed(captions) if t >= start)
	art += rep.label(caption, 640, 608, 40, '#152d45')
	return art


def document(art: str) -> str:
	scene = rep.document(art, 'Opening one bacterial DNA replication fork',
		'Helicase separates paired DNA with wide major and narrow minor grooves. Deposited gyrase '
		'C-alpha chains use an authored rigid-hinge opening synchronized to authored DNA gate '
		'timing: duplex DNA passes through, the break reseals, and extra twist then eases.',
		clamp('bound', 1) + clamp('whole', 0))
	return scene


def scene(t: float, protein: rep.Protein) -> str:
	"""Cut from the overview to the local gyrase mechanism and back."""
	if t <= FORK_VIEW_SECONDS or t >= RESUME:
		return illustration(t, protein)
	return gyrase.closeup(t - FORK_VIEW_SECONDS, protein)


def frame(t: float, protein: rep.Protein) -> str:
	"""Replay the complete chapter without implying reverse molecular motion."""
	return rep.replay(t, CHAPTER_SECONDS, scene, protein)


def closeup_frame(local_time: float) -> int:
	"""Convert a confirmed close-up moment to its sampled chapter frame."""
	frame = round((FORK_VIEW_SECONDS + local_time) * rep.FPS)
	return frame


def build(binary: pathlib.Path) -> None:
	still = FORK_VIEW_SECONDS * rep.FPS
	stills = {0: 'grooves.svg', still: 'fork.svg',
		closeup_frame(BREAK_STILL_TIME): 'gyrase_breaks.svg',
		closeup_frame(PASSAGE_STILL_TIME): 'gyrase_passage.svg',
		closeup_frame(RESEALED_STILL_TIME): 'gyrase_resealed.svg'}
	rep.build(binary, OUT, CHAPTER_SECONDS, frame, document, stills, 'fork.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
