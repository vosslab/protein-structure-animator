#!/usr/bin/env python3
"""Show two linked Okazaki-fragment cycles at a moving bacterial fork."""

import dataclasses
import pathlib

import protein_animator.cli
import protein_animator.native as native
import protein_animator.replication as rep
import protein_animator.synthesis as syn

OUT = native.ROOT / 'output/replication_lagging'
SECONDS = 14
UPPER, LOWER = 145, 455
LEADING, LAGGING = 209, 391
# The two completed fragment ends use successive 24-unit base centers.  Their
# midpoint is the one retained nick that leads to the maturation lesson.
GRID = 22


@dataclasses.dataclass(frozen=True)
class Cycle:
	"""Timing and endpoints for one RNA-primed lagging-strand fragment cycle."""

	primer_right: float
	primer_width: float
	dna_width: float
	prime_start: float
	prime_finish: float
	arrival_start: float
	arrival_finish: float
	engage_finish: float
	dna_finish: float
	release_finish: float
	exit_finish: float


FIRST = Cycle(430, 80, 240, .55, 1.90, 1.95, 2.25, 3.15, 5.20, 5.90, 6.20)
SECOND = Cycle(770, 80, 236, 6.25, 7.60, 7.65, 7.95, 8.85, 10.90, 11.60, 11.90)
# The two fragment ends are adjacent bases, with the nick centered between them.
NICK_LEFT = FIRST.primer_right
NICK_RIGHT = SECOND.primer_right - SECOND.primer_width - SECOND.dna_width


#============================================
def fork_x(t: float) -> float:
	"""Hold a loaded DnaB briefly, then advance the one replication fork."""
	x = 660 + 450 * rep.ease(t, .9, 11.4)
	return x


#============================================
def cycle_state(t: float, cycle: Cycle) -> tuple[float, float, float, float, float, float]:
	"""Return one cycle's ends, protein opacity, arrival, and endpoint progress."""
	# The active site reaches the template before it starts making the RNA.
	primer_start = cycle.prime_start + .6
	primer_left = cycle.primer_right - cycle.primer_width * rep.ease(
		t, primer_start, cycle.prime_finish)
	dna_left = primer_left - cycle.dna_width * rep.ease(t, cycle.engage_finish, cycle.dna_finish)
	primase = rep.ease(t, cycle.prime_start, cycle.prime_start + .6)
	# DnaG clears the primer before Pol III begins its approach, so the handoff
	# never leaves two translucent enzymes on the same small teaching site.
	primase *= 1 - rep.ease(t, cycle.prime_finish, cycle.arrival_start)
	arrival = rep.ease(t, cycle.arrival_start, cycle.arrival_finish)
	polymerase = arrival * (1 - rep.ease(t, cycle.exit_finish - .3, cycle.exit_finish))
	engaging = rep.ease(t, cycle.arrival_finish, cycle.engage_finish)
	releasing = rep.ease(t, cycle.dna_finish, cycle.release_finish)
	endpoint = engaging * (1 - releasing)
	return primer_left, dna_left, primase, polymerase, arrival, endpoint


#============================================
def contact_window(x: float, width: float, opacity: float,
	palette: tuple[str, str, str]) -> str:
	"""Redraw the growing 3-prime tip above a protein contact site."""
	visible = min(38, width)
	if visible <= 0:
		return ''
	art = f'<g opacity="{opacity:.3f}">'
	art += f'<path d="M{x:.1f} {LAGGING:.1f}H{x + visible:.1f}"'
	art += ' stroke="white" stroke-width="25" stroke-linecap="round"/>'
	art += f'<path d="M{x:.1f} {LAGGING:.1f}H{x + visible:.1f}"'
	art += f' stroke="{palette[1]}" stroke-width="18" stroke-linecap="round"/>'
	art += '</g>'
	return art


#============================================
def template_and_leading(t: float, protein: rep.Protein) -> str:
	"""Keep DnaB and leading Pol III in contact with their true growing ends."""
	fork = fork_x(t)
	exposed = fork - 140
	leading_tip = fork - 165
	center = (UPPER + LOWER) / 2
	position = fork - 58
	fraction = (position - (fork - 140)) / 140
	amount = fraction * fraction * (3 - 2 * fraction)
	helicase_y = LOWER + (center + rep.FORK_RADIUS - LOWER) * amount
	art = syn.strand(80, exposed, UPPER, syn.BLUE, 1, phase=GRID)
	art += syn.strand(80, exposed, LOWER, syn.TEAL, -1, phase=GRID)
	art += syn.fork(fork, UPPER, LOWER, 1215)
	art += syn.strand(100, leading_tip, LEADING, syn.DNA, -1, phase=GRID)
	art += rep.place(protein('pol3', 1), leading_tip, LEADING, .58, 0, 1)
	if .9 < t < 11.4:
		art += syn.growth(leading_tip, LEADING)
	art += rep.place(protein('4ESV', 1), position, helicase_y, .68, 0, 1)
	art += f'<g opacity="{rep.ease(t, .2, .8):.3f}">'
	art += rep.label('Leading strand', 222, 79, 29, syn.DNA[0])
	art += rep.label('Fork direction', 1080, 60, 27, '#934700')
	art += syn.arrow(1015, 1145, 91, '#934700') + '</g>'
	return art


#============================================
def fragment(t: float, protein: rep.Protein, cycle: Cycle) -> str:
	"""Stage primase and one complete illustrative Pol III cycle."""
	primer_left, dna_left, primase, polymerase, arrival, endpoint = cycle_state(t, cycle)
	primer_start = cycle.prime_start + .6
	art = ''
	# The red primer remains part of its completed Okazaki fragment.  The contact
	# cue and its 3-prime label end when Pol III arrives, not the molecule itself.
	primer_drawn = primer_left < cycle.primer_right
	if primer_drawn:
		art += syn.strand(primer_left, cycle.primer_right, LAGGING, syn.RNA, 1, phase=GRID)
	if t >= cycle.engage_finish:
		art += syn.strand(dna_left, primer_left, LAGGING, syn.DNA, 1, phase=GRID)
	land = rep.ease(t, cycle.prime_start, primer_start)
	if primase > 0:
		# DnaG approaches the exposed lagging template from below, leaving the
		# leading strand unobscured until its active site reaches the RNA 3-prime end.
		art += rep.place(protein('primase', land), primer_left, LAGGING + 112 * (1 - land),
			.78, 0, primase)
	if t < cycle.arrival_start and land > 0 and primer_drawn:
		art += contact_window(primer_left, cycle.primer_right - primer_left, primase, syn.RNA)
		# The primer's usable terminus remains visible above its bound enzyme.
		art += syn.end(primer_left, LAGGING - 44, 3, syn.RNA[0])
	if polymerase > 0:
		# 5FKU begins DNA-free at the same primer-phosphate pivot as 5FKV.
		# Its registered endpoint interpolation becomes fully visible before the
		# drawn DNA grows; reversing it only stages release, not a measured path.
		# Keep the large Pol III drawing below the lagging strand while it enters
		# and leaves. The modest diagonal keeps its opaque bounds above the caption
		# and clear of DnaB at the fork.
		departure = rep.ease(t, cycle.release_finish, cycle.exit_finish)
		transit = 1 - arrival + departure
		protein_x = dna_left + 92 * transit
		protein_y = LAGGING + 84 * transit
		art += rep.place(protein('pol3_cycle', progress=endpoint), protein_x, protein_y,
			.84, 180, polymerase)
		# The bound interval is the only interval that communicates DNA growth.
		synthesizing = cycle.engage_finish <= t < cycle.dna_finish
		if synthesizing:
			art += contact_window(dna_left, primer_left - dna_left, polymerase, syn.DNA)
			art += syn.growth(dna_left, LAGGING, -1)
			art += f'<g opacity="{polymerase:.3f}">'
			art += syn.arrow(dna_left + 95, dna_left + 18, 277, syn.DNA[0]) + '</g>'
	return art


#============================================
def polarity(t: float) -> str:
	"""Show endpoints only after product exists and bracket its later handoff."""
	if t < .45:
		return ''
	art = syn.end(56, UPPER - 12, 3, syn.BLUE[0])
	art += syn.end(56, LOWER + 45, 5, syn.TEAL[0])
	if t >= SECOND.exit_finish:
		art += '<path d="M104 500v21h666v-21" fill="none" stroke="white" stroke-width="10"/>'
		art += '<path d="M104 500v21h666v-21" fill="none" stroke="#38236f" stroke-width="4"/>'
		art += rep.label('Two Okazaki fragments', 437, 560, 31, syn.INK)
		middle = (NICK_LEFT + NICK_RIGHT) / 2
		# A narrow interruption across the daughter strand keeps the final nick
		# visible before the gold callout identifies it.
		art += f'<path d="M{middle:.1f} {LAGGING - 14:.1f}V{LAGGING + 14:.1f}" '
		art += 'fill="none" stroke="white" stroke-width="12" stroke-linecap="round"/>'
		art += f'<circle cx="{middle:.1f}" cy="{LAGGING:.1f}" r="5" fill="#f0bd47" '
		art += 'stroke="white" stroke-width="5"/><circle '
		art += f'cx="{middle:.1f}" cy="{LAGGING:.1f}" r="5" fill="none" '
		art += 'stroke="#8f671b" stroke-width="2"/>'
	return art


#============================================
def scene(t: float, protein: rep.Protein) -> str:
	"""Use one moving fork and two shared cycle definitions for lagging synthesis."""
	art = '<g>' + template_and_leading(t, protein)
	art += fragment(t, protein, FIRST)
	art += fragment(t, protein, SECOND)
	art += polarity(t) + '</g>'
	cues = [(0, 'One fork makes two new strands.'),
		(.7, 'Primase makes an RNA primer.'),
		(2.0, 'Pol III arrives and engages the beta clamp.'),
		(3.2, 'Pol III extends the primer 5&#8242; to 3&#8242;.'),
		(5.2, 'Pol III lets go of this fragment.'),
		(6.3, 'Fork motion exposes another primer site.'),
		(7.7, 'Pol III arrives and engages the next beta clamp.'),
		(8.9, 'Pol III makes the next fragment away from the fork.'),
		(10.9, 'Pol III lets go of this fragment.'),
		(11.8, 'One nick remains between two fragments.')]
	art += rep.caption(t, cues)
	return art


#============================================
def frame(t: float, protein: rep.Protein) -> str:
	"""Fade through transparency at the seam without reversing synthesis."""
	art = rep.replay(t, SECONDS, scene, protein)
	return art


#============================================
def document(body: str) -> str:
	"""Provide a concise accessible description for the standalone animation."""
	art = rep.document(body, 'Lagging-strand synthesis at a bacterial replication fork',
		'Loaded helicase opens a moving fork. Primase and one DNA polymerase III make two '
		'RNA-primed Okazaki fragments away from the fork. The lagging polymerase uses an '
		'illustrative registered interpolation from DNA-free 5FKU to DNA-bound 5FKV, then '
		'reverses for release; it does not show a measured pathway, rates, or attached DNA '
		'in the apo structure.')
	return art


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render one scene definition as editable SVG and classroom delivery media."""
	still = 9 * rep.FPS
	stills = {int(2.7 * rep.FPS): 'engaging_first.svg',
		int(5.5 * rep.FPS): 'releasing_first.svg', still: 'second_cycle.svg',
		round(SECOND.exit_finish * rep.FPS): 'fragments.svg'}
	rep.build(binary, OUT, SECONDS, frame, document, stills, 'second_cycle.svg')


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
