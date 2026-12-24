"""Shared classroom geometry for a type IIA topoisomerase DNA gate."""

import dataclasses

import protein_animator.replication as rep


PURPLE = '#6d3fa0'
PURPLE_LIGHT = '#c6a6ef'
GOLD = '#f2d779'
UPPER_Y = 244
LOWER_Y = 376
LEFT_BOUND = 198
RIGHT_BOUND = 1082
PITCH = 34
BASE_INDICES = tuple(range(-13, 13))
# The cuts fall between adjacent base positions, separated by four base-pair pitches.
UPPER_CUT = 640 + 2 * PITCH
CUT_STAGGER = 4 * PITCH
LOWER_CUT = UPPER_CUT - CUT_STAGGER
OPEN_DISTANCE = 148
VISIBLE_CUT_GAP = 26


@dataclasses.dataclass(frozen=True)
class GateState:
	"""Named timing and geometry values for one local eight-second gate view."""

	phase: str
	cleavage: float
	opening: float
	passage: float
	resealing: float
	gate_open: float
	left_offset: float
	right_offset: float
	cut_gap: float


#============================================
def state(elapsed: float) -> GateState:
	"""Return the local type IIA DNA-gate state at ``elapsed`` seconds.

	Args:
		elapsed: Local closeup time from zero through eight seconds.

	Returns:
		Named geometry values for the current gate state.

	Raises:
		ValueError: If the local closeup time is outside its eight-second range.
	"""
	if not 0 <= elapsed <= 8:
		raise ValueError('Type IIA gate time must be between 0 and 8 seconds.')
	cleavage = float(rep.ease(elapsed, 1.3, 1.6))
	opening = float(rep.ease(elapsed, 2.6, 3.3))
	passage = float(rep.ease(elapsed, 3.3, 5.3))
	resealing = float(rep.ease(elapsed, 5.5, 6.6))
	gate_open = opening * (1 - resealing)
	if elapsed < 1.3:
		phase = 'sites_lit'
	elif elapsed < 2.6:
		phase = 'backbones_cut'
	elif elapsed < 3.3:
		phase = 'gate_opening'
	elif elapsed < 5.5:
		phase = 'duplex_passage'
	elif elapsed < 6.6:
		phase = 'gate_closing'
	else:
		phase = 'backbones_resealed'
	cut_gap = VISIBLE_CUT_GAP * cleavage * (1 - resealing)
	return GateState(phase, cleavage, opening, passage, resealing, gate_open,
		-OPEN_DISTANCE * gate_open, OPEN_DISTANCE * gate_open, cut_gap)


#============================================
def base_x(index: int) -> float:
	"""Return the centered x coordinate for one of the 26 drawn base pairs."""
	x = 640 + (index + .5) * PITCH
	return x


#============================================
def fragment(start: float, end: float, y: float, indices: tuple[int, ...], offset: float,
	palette: tuple[str, str, str]) -> str:
	"""Draw one translated rail fragment and every one of its retained base stubs."""
	ink, color, light = palette
	direction = 1 if y == UPPER_Y else -1
	art = '<g fill="none" stroke-linecap="butt" stroke-linejoin="round">'
	art += f'<path d="M{start + offset:.1f} {y}H{end + offset:.1f}"'
	art += f' stroke="{ink}" stroke-width="27"/>'
	art += f'<path d="M{start + offset:.1f} {y}H{end + offset:.1f}"'
	art += f' stroke="{color}" stroke-width="19"/>'
	art += f'<path d="M{start + offset:.1f} {y - 4:.1f}H{end + offset:.1f}"'
	art += f' stroke="{light}" stroke-width="4"/>'
	for index in indices:
		x = base_x(index) + offset
		art += f'<path d="M{x:.1f} {y}V{y + direction * 42}" stroke="{ink}" stroke-width="11"/>'
		art += f'<path d="M{x:.1f} {y}V{y + direction * 42}" stroke="{light}" stroke-width="5"/>'
	art += '</g>'
	return art


#============================================
def rung(index: int, upper_offset: float, lower_offset: float, opacity: float = 1) -> str:
	"""Draw a pairing anchored to the two retained base stubs at one base position."""
	upper_x = base_x(index) + upper_offset
	lower_x = base_x(index) + lower_offset
	art = f'<path d="M{upper_x:.1f} {UPPER_Y + 42}L{lower_x:.1f} {LOWER_Y - 42}" fill="none"'
	art += f' stroke="{GOLD}" stroke-width="8" stroke-linecap="butt" opacity="{opacity:.3f}"/>'
	return art


#============================================
def cut_marker(x: float, y: float, opacity: float) -> str:
	"""Circle a selected phosphodiester bond before the visible break takes over."""
	if opacity <= 0:
		return ''
	art = f'<g opacity="{opacity:.3f}"><circle cx="{x}" cy="{y}" r="22" fill="none"'
	art += ' stroke="white" stroke-width="9"/>'
	art += f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#ef9d20"'
	art += ' stroke-width="5"/></g>'
	return art


#============================================
def held_end(x: float, y: float, vertical_direction: int, horizontal_direction: int,
	opacity: float, show_end: bool) -> str:
	"""Show a protein grip beside, rather than over, a cut 5-prime terminus."""
	if opacity <= 0:
		return ''
	grip_x = x + horizontal_direction * 19
	grip_y = y + vertical_direction * 52
	art = f'<g opacity="{opacity:.3f}" stroke-linecap="round" stroke-linejoin="round">'
	art += f'<path d="M{x:.1f} {y:.1f}H{grip_x:.1f}V{grip_y:.1f}" fill="none"'
	art += ' stroke="white" stroke-width="17"/>'
	art += f'<path d="M{x:.1f} {y:.1f}H{grip_x:.1f}V{grip_y:.1f}" fill="none"'
	art += f' stroke="{PURPLE}" stroke-width="10"/>'
	art += f'<circle cx="{grip_x:.1f}" cy="{grip_y:.1f}" r="10" fill="{PURPLE_LIGHT}"'
	art += f' stroke="{PURPLE}" stroke-width="5"/>'
	if show_end:
		# Leave a 12-pixel edge gap: above the upper grip and below the lower grip.
		label_y = grip_y - 28 if vertical_direction < 0 else grip_y + 48
		art += f'<text x="{grip_x:.1f}" y="{label_y:.1f}" font-size="27" fill="{PURPLE}"'
		art += ' stroke="white" stroke-width="6" paint-order="stroke">5&#8242;</text>'
	art += '</g>'
	return art


#============================================
def gate_dna(values: GateState, upper: tuple[str, str, str], lower: tuple[str, str, str],
	show_ends: bool) -> str:
	"""Draw all 26 staggered G-segment base pairs, cut and translated as needed."""
	upper_left = tuple(index for index in BASE_INDICES if index <= 1)
	upper_right = tuple(index for index in BASE_INDICES if index >= 2)
	lower_left = tuple(index for index in BASE_INDICES if index <= -3)
	lower_right = tuple(index for index in BASE_INDICES if index >= -2)
	upper_left_end = UPPER_CUT - values.cut_gap / 2
	upper_right_start = UPPER_CUT + values.cut_gap / 2
	lower_left_end = LOWER_CUT - values.cut_gap / 2
	lower_right_start = LOWER_CUT + values.cut_gap / 2
	# The outer pairs travel with their intact DNA pieces throughout the gate motion.
	art = ''.join(rung(index, values.left_offset, values.left_offset) for index in range(-13, -2))
	art += ''.join(rung(index, values.right_offset, values.right_offset) for index in range(2, 13))
	# Central pairs remain attached to their stubs, fading only as the gate separates.
	separation = values.right_offset - values.left_offset
	central_opacity = 1 - rep.ease(separation, 0, PITCH * .5)
	if central_opacity > 0:
		for index in range(-2, 2):
			art += rung(index, values.left_offset, values.right_offset, central_opacity)
	art += fragment(LEFT_BOUND, upper_left_end, UPPER_Y, upper_left, values.left_offset, upper)
	art += fragment(upper_right_start, RIGHT_BOUND, UPPER_Y, upper_right, values.right_offset, upper)
	art += fragment(LEFT_BOUND, lower_left_end, LOWER_Y, lower_left, values.left_offset, lower)
	art += fragment(lower_right_start, RIGHT_BOUND, LOWER_Y, lower_right, values.right_offset, lower)
	held_alpha = values.cleavage * (1 - values.resealing)
	art += held_end(upper_left_end + values.left_offset, UPPER_Y, -1, -1, held_alpha, show_ends)
	art += held_end(lower_right_start + values.right_offset, LOWER_Y, 1, 1, held_alpha, show_ends)
	marker_alpha = 1 - values.cleavage
	art += cut_marker(UPPER_CUT, UPPER_Y, marker_alpha)
	art += cut_marker(LOWER_CUT, LOWER_Y, marker_alpha)
	if show_ends:
		art += rep.label('3&#8242;', LEFT_BOUND - 24 + values.left_offset, UPPER_Y - 29, 25, upper[0])
		art += rep.label('5&#8242;', RIGHT_BOUND + 24 + values.right_offset, UPPER_Y - 29, 25, upper[0])
		art += rep.label('5&#8242;', LEFT_BOUND - 24 + values.left_offset, LOWER_Y + 42, 25, lower[0])
		art += rep.label('3&#8242;', RIGHT_BOUND + 24 + values.right_offset, LOWER_Y + 42, 25, lower[0])
	return art


#============================================
def transport(values: GateState, carried: tuple[str, str, str], partner: tuple[str, str, str]) -> str:
	"""Show an intact T-segment above the gate, then carry it through the opening."""
	arrival = rep.ease(values.opening, .75, 1)
	visible = arrival * (1 - rep.ease(values.resealing, .4, 1))
	if visible <= 0:
		return ''
	y = 157 + 338 * values.passage
	partner_ink, partner_color, _ = partner
	_, carried_color, _ = carried
	art = f'<g opacity="{visible:.3f}" transform="translate(640 {y:.1f})">'
	art += f'<ellipse rx="58" ry="46" fill="white" fill-opacity=".95" stroke="{partner_ink}"'
	art += ' stroke-width="8"/>'
	art += f'<path d="M-43 -13A45 34 0 0 1 43 -13" fill="none" stroke="{carried_color}"'
	art += ' stroke-width="15" stroke-linecap="round"/>'
	art += f'<path d="M43 13A45 34 0 0 1 -43 13" fill="none" stroke="{partner_color}"'
	art += ' stroke-width="15" stroke-linecap="round"/>'
	art += f'<path d="M0 -24V24" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/></g>'
	return art


#============================================
def drawing(values: GateState, upper: tuple[str, str, str], lower: tuple[str, str, str],
	carried: tuple[str, str, str], partner: tuple[str, str, str], show_ends: bool = True) -> str:
	"""Return the complete reusable type IIA gate drawing for a 1280 by 640 canvas.

	Args:
		values: Time-derived gate geometry.
		upper: Palette for the upper G-segment strand.
		lower: Palette for the lower G-segment strand.
		carried: Palette for one T-segment strand.
		partner: Palette for the other T-segment strand.
		show_ends: Whether to label visible 3-prime and 5-prime termini.

	Returns:
		SVG for the cut gate, protein grips, and transported duplex.
	"""
	art = gate_dna(values, upper, lower, show_ends)
	art += transport(values, carried, partner)
	return art
