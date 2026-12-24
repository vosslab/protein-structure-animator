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
def flap(x: float, opacity: float) -> str:
	"""Show displaced RNA in front of Pol I at its moving replacement edge."""
	path = f'M{x:.1f} {DAUGHTER_Y:.1f}C{x + 24:.1f} 282 {x + 56:.1f} 272'
	path += f' {x + 82:.1f} 231'
	art = f'<g opacity="{opacity:.3f}"><path d="{path}" fill="none"'
	art += f' stroke="{syn.RNA[0]}" stroke-width="22" stroke-linecap="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{syn.RNA[1]}" stroke-width="16"'
	art += ' stroke-linecap="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{syn.RNA[2]}" stroke-width="3"'
	art += ' stroke-linecap="round" transform="translate(0 -3)"/>'
	for offset, rise in ((22, 282), (49, 272), (75, 244)):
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
	"""Keep the final nick chemistry visible above the ligase foreground."""
	art = f'<g opacity="{opacity:.3f}">'
	art += '<path d="M305 154L' + f'{x - 11:.1f} 279" fill="none" stroke="white"'
	art += ' stroke-width="9" stroke-linecap="round"/>'
	art += '<path d="M305 154L' + f'{x - 11:.1f} 279" fill="none" stroke="{syn.INK}"'
	art += ' stroke-width="3" stroke-linecap="round"/>'
	art += '<path d="M710 154L' + f'{x + 11:.1f} 279" fill="none" stroke="white"'
	art += ' stroke-width="9" stroke-linecap="round"/>'
	art += '<path d="M710 154L' + f'{x + 11:.1f} 279" fill="none" stroke="{syn.INK}"'
	art += ' stroke-width="3" stroke-linecap="round"/>'
	art += rep.label('5&#8242; phosphate', 235, 145, 25, syn.INK)
	art += rep.label('3&#8242; OH', 780, 145, 25, syn.INK) + '</g>'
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
	"""Restore the two substrates directly at the exposed active-site pivot."""
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x - 23:.1f} {DAUGHTER_Y:.1f}H{x + 23:.1f}"'
	art += ' stroke="white" stroke-width="22" stroke-linecap="round"/>'
	art += f'<path d="M{x - 23:.1f} {DAUGHTER_Y:.1f}H{x:.1f}"'
	art += f' stroke="{left[1]}" stroke-width="17" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {DAUGHTER_Y:.1f}H{x + 23:.1f}"'
	art += f' stroke="{syn.DNA[1]}" stroke-width="17" stroke-linecap="round"/>'
	art += '</g>'
	return art


#============================================
def ligase_opacity(t: float) -> float:
	"""Use the same LigA visibility for its deposited pose and nick foreground."""
	return rep.ease(t, 8.6, 10.0) - rep.ease(t, 12.0, 12.7)


#============================================
def proteins(t: float, protein: rep.Protein) -> str:
	"""Dock Pol I at the moving boundary and LigA directly over the final nick."""
	art = ''
	pol_i = rep.ease(t, 1.7, 3.1) - rep.ease(t, 7.5, 8.4)
	if pol_i:
		x = action_x(t)
		art += rep.place(protein('pol1', 1), x, DAUGHTER_Y, 1.28, opacity=pol_i)
		art += f'<g opacity="{pol_i:.3f}">'
		art += rep.label('DNA polymerase I', x, 73, 37, '#9a5a16') + '</g>'
	ligase = ligase_opacity(t)
	if ligase:
		art += rep.place(protein('ligase', 1), RNA_LEFT, DAUGHTER_Y, 1.18, opacity=ligase)
		art += f'<g opacity="{ligase:.3f}">'
		art += rep.label('DNA ligase', RNA_LEFT, 73, 37, '#a03a5d') + '</g>'
	return art


#============================================
def overlays(t: float) -> str:
	"""Put changing chemistry over the deposited protein drawings."""
	x = action_x(t)
	art = starting_nick(t)
	if 1.7 < t < 7.4:
		art += contact_window(x, rep.ease(t, 1.7, 3.1), syn.RNA)
	if 3.2 < t < 7.4:
		flap_alpha = rep.ease(t, 3.2, 3.65) * (1 - rep.ease(t, 7.1, 7.4))
		art += flap(x, flap_alpha)
		art += syn.growth(x, DAUGHTER_Y, -1)
		art += syn.arrow(x + 90, x - 90, 510, syn.DNA[0])
	if t >= 7.4:
		ligase = ligase_opacity(t)
		art += contact_window(RNA_LEFT, ligase, syn.DNA)
		visible = 1 - rep.ease(t, 10.5, 11.3)
		art += nick(RNA_LEFT, visible)
		labels = rep.ease(t, 7.6, 8.3) * (1 - rep.ease(t, 10.1, 10.4))
		art += final_nick_labels(RNA_LEFT, labels)
	return art


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Stage primer replacement and nick sealing as two separate protein actions."""
	art = substrate(t) + initial_break(t) + proteins(t, protein) + overlays(t)
	cues = [(0, 'An RNA primer remains between two DNA fragments.'),
		(1.8, 'Pol I binds at the newer fragment\'s 3&#8242; end.'),
		(3.3, 'Pol I displaces RNA and replaces it with DNA to the left.'),
		(7.5, 'Every nucleotide is DNA. One nick remains.'),
		(8.8, 'Ligase joins the 3&#8242; OH to the 5&#8242; phosphate.'),
		(11.2, 'The lagging-strand DNA is continuous.')]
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
		'five-prime phosphate. Protein positions are staged around deposited structures.')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render editable stills and delivery media from the one scene definition."""
	rep.build(binary, OUT, SECONDS, frame, document,
		{6 * rep.FPS: 'replacement.svg', 10 * rep.FPS: 'nick.svg',
			12 * rep.FPS: 'sealed.svg'}, 'nick.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
