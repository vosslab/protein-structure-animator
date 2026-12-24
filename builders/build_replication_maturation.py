#!/usr/bin/env python3
"""Replace one RNA primer with DNA, then seal the last nick."""

import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn

OUT = native.ROOT / 'output/replication_maturation'
SECONDS = 14
TEMPLATE_Y = 364
DAUGHTER_Y = 300
LEFT, RNA_LEFT, RNA_RIGHT, RIGHT = 90, 438, 750, 1170
PHASE = 18


#============================================
def action_x(t: float) -> float:
	"""Keep Pol I's working 3-prime end on one continuous leftward path."""
	return RNA_RIGHT - (RNA_RIGHT - RNA_LEFT) * rep.ease(t, 3.2, 7.4)


#============================================
def flap(x: float, opacity: float, length: float) -> str:
	"""Show displaced RNA in front of Pol I at its moving replacement edge."""
	curve = length * .68
	path = f'M{x:.1f} {DAUGHTER_Y:.1f}C{x + length * .29:.1f} 282'
	path += f' {x + curve:.1f} 272 {x + length:.1f} 231'
	art = f'<g opacity="{opacity:.3f}"><path d="{path}" fill="none"'
	art += f' stroke="{syn.RNA[0]}" stroke-width="22" stroke-linecap="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{syn.RNA[1]}" stroke-width="16"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{syn.RNA[2]}" stroke-width="3"'
	art += ' stroke-linecap="round" transform="translate(0 -3)"/>'
	for fraction, rise in ((.27, 282), (.60, 272), (.91, 244)):
		offset = length * fraction
		art += f'<circle cx="{x + offset:.1f}" cy="{rise}" r="7" fill="{syn.RNA[1]}"'
		art += f' stroke="{syn.RNA[0]}" stroke-width="2"/>'
	return art + '</g>'


#============================================
def nick(x: float, opacity: float) -> str:
	"""Draw the one final ligase substrate with its two chemically distinct ends."""
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x - 13:.1f} {DAUGHTER_Y:.1f}H{x + 13:.1f}"'
	art += ' stroke="white" stroke-width="25" stroke-linecap="round"/>'
	art += f'<circle cx="{x - 11:.1f}" cy="{DAUGHTER_Y:.1f}" r="8" fill="#f0bd47"'
	art += ' stroke="#8f671b" stroke-width="3"/>'
	art += f'<circle cx="{x + 11:.1f}" cy="{DAUGHTER_Y:.1f}" r="8" fill="white"'
	art += f' stroke="{syn.DNA[0]}" stroke-width="3"/>'
	art += '</g>'
	return art


#============================================
def final_nick_labels(x: float, opacity: float) -> str:
	"""Name both exposed nick ends while LigA clasps their fixed anchor."""
	art = f'<g opacity="{opacity:.3f}">'
	art += '<path d="M274 142L' + f'{x - 11:.1f} 276" fill="none" stroke="white"'
	art += ' stroke-width="10" stroke-linecap="round"/>'
	art += '<path d="M274 142L' + f'{x - 11:.1f} 276" fill="none" stroke="{syn.INK}"'
	art += ' stroke-width="3" stroke-linecap="round"/>'
	art += '<path d="M824 142L' + f'{x + 11:.1f} 276" fill="none" stroke="white"'
	art += ' stroke-width="10" stroke-linecap="round"/>'
	art += '<path d="M824 142L' + f'{x + 11:.1f} 276" fill="none" stroke="{syn.INK}"'
	art += ' stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('5&#8242; phosphate', 215, 130, 30, syn.INK)
	art += rep.label('3&#8242; OH', 884, 130, 30, syn.INK) + '</g>'
	return art


#============================================
def initial_break(t: float) -> str:
	"""Keep the initial RNA--DNA nick visible until replacement begins."""
	alpha = 1 - rep.ease(t, 3.05, 3.2)
	art = f'<g opacity="{alpha:.3f}">'
	art += f'<path d="M{RNA_RIGHT - 6} {DAUGHTER_Y}H{RNA_RIGHT + 6}"'
	art += ' stroke="white" stroke-width="25" stroke-linecap="round"/>'
	return art + '</g>'


#============================================
def starting_nick(t: float) -> str:
	"""Name the first nick before Pol I covers the primer-template junction."""
	alpha = 1 - rep.ease(t, 1.55, 1.85)
	art = f'<g opacity="{alpha:.3f}">'
	art += f'<path d="M860 190L{RNA_RIGHT} 283" fill="none"'
	art += ' stroke="white" stroke-width="9" stroke-linecap="round"/>'
	art += f'<path d="M860 190L{RNA_RIGHT} 283" fill="none"'
	art += f' stroke="{syn.INK}" stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('RNA primer', 510, 220, 31, syn.RNA[0])
	art += rep.label('Nick', 860, 180, 29, syn.INK)
	art += rep.label('5&#8242;', RNA_RIGHT - 24, 280, 24, syn.RNA[0])
	art += rep.label('3&#8242;', RNA_RIGHT + 28, 280, 24, syn.DNA[0])
	return art + '</g>'


#============================================
def substrate(t: float) -> str:
	"""Draw an aligned template and the changing RNA-DNA daughter strand."""
	x = action_x(t)
	art = syn.strand(LEFT, RIGHT, TEMPLATE_Y, syn.TEAL, -1, phase=PHASE)
	if x > RNA_LEFT:
		art += syn.strand(LEFT, RNA_LEFT, DAUGHTER_Y, syn.DNA, 1, phase=PHASE)
		art += syn.strand(RNA_LEFT, x, DAUGHTER_Y, syn.RNA, 1, phase=PHASE)
		art += syn.strand(x, RIGHT, DAUGHTER_Y, syn.DNA, 1, phase=PHASE)
	else:
		art += syn.strand(LEFT, RIGHT, DAUGHTER_Y, syn.DNA, 1, phase=PHASE)
	art += syn.end(LEFT - 22, TEMPLATE_Y + 54, 5, syn.TEAL[0])
	art += syn.end(RIGHT + 22, TEMPLATE_Y + 54, 3, syn.TEAL[0])
	art += syn.end(LEFT - 22, DAUGHTER_Y - 49, 3, syn.DNA[0])
	art += syn.end(RIGHT + 22, DAUGHTER_Y - 49, 5, syn.DNA[0])
	return art


#============================================
def contact_window(x: float, opacity: float, left: tuple[str, str, str]) -> str:
	"""Expose a wide, sharp foreground view of the exact working junction."""
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x - 42:.1f} {DAUGHTER_Y:.1f}H{x + 42:.1f}"'
	art += ' stroke="white" stroke-width="26" stroke-linecap="round"/>'
	art += f'<path d="M{x - 42:.1f} {DAUGHTER_Y:.1f}H{x:.1f}"'
	art += f' stroke="{left[1]}" stroke-width="17" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y:.1f}H{x + 42:.1f}"'
	art += f' stroke="{syn.DNA[1]}" stroke-width="17" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y - 19:.1f}V{DAUGHTER_Y + 19:.1f}"'
	art += ' stroke="white" stroke-width="7" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y - 19:.1f}V{DAUGHTER_Y + 19:.1f}"'
	art += f' stroke="{syn.DNA[0]}" stroke-width="3" stroke-linecap="round"/>'
	art += '</g>'
	return art


#============================================
def pol_i_opacity(t: float) -> float:
	"""Keep Pol I mostly opaque from its arrival through replacement."""
	return rep.ease(t, 1.15, 1.65) * (1 - rep.ease(t, 7.15, 7.7))


#============================================
def pol_i_cycle_progress(t: float) -> float:
	"""Move once from the registered open Pol I state to closed and back."""
	if t <= 3.8:
		return 1 - rep.ease(t, 2.55, 3.8)
	if t <= 5.8:
		return 0
	return rep.ease(t, 5.8, 7.15)


#============================================
def moving_loop_callout(t: float, x: float, closure: float) -> str:
	"""Briefly point out Pol I's highlighted mobile loop without crowding the fork."""
	opacity = rep.ease(t, 2.55, 2.85) * (1 - rep.ease(t, 5.15, 5.4))
	art = f'<g opacity="{opacity:.3f}">'
	path = f'M{x - 270:.1f} 210L{x - 103:.1f} {322 + 20 * closure:.1f}'
	art += f'<path d="{path}" fill="none" stroke="white" stroke-width="9"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="{path}" fill="none"'
	art += ' stroke="#8f671b" stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('Moving loop', x - 305, 196, 30, '#8f671b') + '</g>'
	return art


#============================================
def ligase_opacity(t: float) -> float:
	"""Keep LigA mostly opaque while it approaches, clasps, and leaves the nick."""
	return rep.ease(t, 8.15, 8.65) * (1 - rep.ease(t, 12.05, 12.65))


#============================================
def seal_bond(x: float, progress: float, opacity: float) -> str:
	"""Draw one continuous phosphodiester bond growing across the former nick."""
	length = 22 * progress
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y:.1f}H{x + length:.1f}" fill="none"'
	art += ' stroke="white" stroke-width="24" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y:.1f}H{x + length:.1f}" fill="none"'
	art += f' stroke="{syn.DNA[1]}" stroke-width="17" stroke-linecap="round"/>'
	art += '</g>'
	return art


#============================================
def proteins(t: float, protein: rep.Protein) -> str:
	"""Bring each deposited protein rigidly from its arrival view to its anchor."""
	art = ''
	pol_i = pol_i_opacity(t)
	if pol_i:
		x = action_x(t)
		arrival = rep.ease(t, 1.15, 2.55)
		approach = 1 - arrival
		if t < 2.55:
			art += rep.place(protein('pol1', arrival), x + 112 * approach,
				DAUGHTER_Y - 76 * approach, 1.28, opacity=pol_i)
		else:
			# The 8OOY open endpoint matches the docked Pol I pose at this same pivot.
			progress = pol_i_cycle_progress(t)
			closure = 1 - progress
			art += rep.place(protein('pol1_cycle', progress=progress),
				x, DAUGHTER_Y, 1.28, opacity=pol_i)
			art += moving_loop_callout(t, x, closure)
		title_alpha = pol_i * rep.ease(t, 2.05, 2.55)
		art += f'<g opacity="{title_alpha:.3f}">'
		art += rep.label('DNA polymerase I', x, 73, 37, '#9a5a16') + '</g>'
	ligase = ligase_opacity(t)
	if ligase:
		arrival = rep.ease(t, 8.15, 9.55)
		approach = 1 - arrival
		art += rep.place(protein('ligase', arrival), RNA_LEFT + 132 * approach,
			DAUGHTER_Y - 92 * approach, 1.18, opacity=ligase)
		title_alpha = ligase * rep.ease(t, 9.05, 9.55)
		art += f'<g opacity="{title_alpha:.3f}">'
		art += rep.label('DNA ligase', RNA_LEFT, 73, 37, '#a03a5d') + '</g>'
	return art


#============================================
def overlays(t: float) -> str:
	"""Put changing chemistry over the deposited protein drawings."""
	x = action_x(t)
	art = starting_nick(t)
	if 2.35 <= t < 7.4:
		art += contact_window(x, rep.ease(t, 2.35, 2.75), syn.RNA)
	if 3.2 < t < 7.4:
		withdrawal = rep.ease(t, 6.9, 7.4)
		flap_alpha = rep.ease(t, 3.2, 3.65) * (1 - withdrawal)
		art += flap(x, flap_alpha, 82 * (1 - withdrawal))
		# Pol I adds DNA only while it is actively replacing the RNA primer.
		art += syn.growth(x, DAUGHTER_Y, -1)
		art += rep.label('3&#8242; growing end', x, 480, 23, syn.DNA[0])
		art += syn.arrow(x + 90, x - 90, 522, syn.DNA[0])
	if t >= 7.4:
		ligase = ligase_opacity(t)
		seal_progress = rep.ease(t, 10.65, 11.45)
		departure = 1 - rep.ease(t, 12.05, 12.65)
		visible = (1 - seal_progress) * departure
		if ligase * visible:
			art += contact_window(RNA_LEFT, ligase * visible, syn.DNA)
		if visible:
			art += nick(RNA_LEFT, visible)
		labels = rep.ease(t, 9.15, 9.7) * (1 - rep.ease(t, 10.45, 10.7))
		if labels * departure:
			art += final_nick_labels(RNA_LEFT, labels * departure)
		if seal_progress * departure:
			art += seal_bond(RNA_LEFT - 11, seal_progress, departure)
	return art


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Stage rigid protein arrival, primer replacement, nick clasping, and sealing."""
	art = substrate(t) + initial_break(t) + proteins(t, protein) + overlays(t)
	cues = [(0, 'An RNA primer remains between two DNA fragments.'),
		(1.2, 'Pol I approaches the newer fragment\'s 3&#8242; end.'),
		(2.6, 'Pol I binds at the RNA-DNA boundary.'),
		(3.3, 'Pol I displaces RNA and replaces it with DNA to the left.'),
		(7.5, 'Every nucleotide is DNA. One nick remains.'),
		(8.2, 'Ligase approaches the exposed nick.'),
		(9.6, 'Ligase clasps the 3&#8242; OH and 5&#8242; phosphate.'),
		(10.7, 'Ligase seals the nick.'),
		(11.5, 'The lagging-strand DNA is continuous.')]
	return art + rep.caption(t, cues)


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Use a transparent fade before replaying the same chemical sequence."""
	return rep.replay(t, SECONDS, scene, protein)


#============================================
def document(body: str) -> str:
	"""Name the deposited proteins and the staged DNA chemistry in this SVG."""
	return rep.document(body, 'Replacing an RNA primer and sealing a DNA nick',
		'DNA polymerase I replaces an RNA primer on a lagging-strand fragment. '
		'DNA ligase seals the remaining nick between a three-prime hydroxyl and a '
		'five-prime phosphate. Pol I uses the registered closed 8OO6 and open 8OOY '
		'pair once, with schematic timing that does not claim one motion per nucleotide. '
		'Ligase remains rigid during its staged arrival and departure.')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render editable stills and delivery media from the one scene definition."""
	rep.build(binary, OUT, SECONDS, frame, document,
		{6 * rep.FPS: 'replacement.svg', 10 * rep.FPS: 'nick.svg',
			12 * rep.FPS: 'sealed.svg'}, 'nick.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
