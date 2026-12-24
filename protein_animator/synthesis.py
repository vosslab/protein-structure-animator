"""Editable DNA and RNA primitives for the replication teaching sequence."""

import math

import protein_animator.replication as rep

BLUE = rep.BLUE
TEAL = rep.TEAL
DNA = ('#38236f', '#7055c8', '#c5b6ff')
RNA = ('#8d2e21', '#dc5a36', '#ffaf91')
INK = '#183651'


def _line(points: list[tuple[float, float]], palette: tuple[str, str, str],
	width: float = 18) -> str:
	"""Paint a readable backbone with a dark edge and a narrow highlight."""
	coords = ' '.join(f'{x:.1f},{y:.1f}' for x, y in points)
	dark, main, light = palette
	art = f'<polyline points="{coords}" fill="none" stroke="{dark}"'
	art += f' stroke-width="{width + 6:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<polyline points="{coords}" fill="none" stroke="{main}"'
	art += f' stroke-width="{width:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<polyline points="{coords}" fill="none" stroke="{light}"'
	art += ' stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
	art += ' transform="translate(0 -3)"/>'
	return art


def _grid(x1: float, x2: float, pitch: float, phase: float) -> list[float]:
	"""Return anchored base positions, independent of the direction of a strand."""
	left, right = sorted((x1, x2))
	first = math.ceil((left - phase) / pitch)
	positions = []
	index = first
	while phase + index * pitch <= right:
		positions.append(phase + index * pitch)
		index += 1
	return positions


def strand(x1: float, x2: float, y: float, palette: tuple[str, str, str], toward: int,
	*, pitch: float = 24, phase: float = 0) -> str:
	"""Draw one horizontal nucleic-acid backbone and its inward-facing base halves."""
	if toward not in (-1, 1):
		raise ValueError('toward must be -1 or 1')
	if pitch <= 0:
		raise ValueError('pitch must be positive')
	if x1 == x2:
		return ''
	art = '<g>'
	beads = ''
	dark, main, light = palette
	for x in _grid(x1, x2, pitch, phase):
		base_y = y + toward * 32
		art += f'<path d="M{x:.1f} {y:.1f}V{base_y:.1f}" stroke="{dark}"'
		art += ' stroke-width="9" stroke-linecap="round"/>'
		art += f'<path d="M{x:.1f} {y:.1f}V{base_y:.1f}" stroke="{light}"'
		art += ' stroke-width="4" stroke-linecap="round"/>'
		if palette == RNA:
			# Beads make the short RNA primer recognizable without relying on red alone.
			beads += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{main}"'
			beads += f' stroke="{dark}" stroke-width="2"/>'
	# Base stubs sit behind the backbone so their roots remain clean at teaching size.
	art += _line([(x1, y), (x2, y)], palette) + beads + '</g>'
	return art


def end(x: float, y: float, prime: int, color: str = INK) -> str:
	"""Label a visible 3-prime or 5-prime terminus with the standard prime mark."""
	if prime not in (3, 5):
		raise ValueError('prime must be 3 or 5')
	art = rep.label(f'{prime}&#8242;', x, y, 27, color)
	return art


def arrow(x1: float, x2: float, y: float, color: str = INK) -> str:
	"""Draw a white-keylined arrow that retains its direction over molecular art."""
	if x1 == x2:
		return ''
	direction = 1 if x2 > x1 else -1
	head = 15 * direction
	path = f'M{x1:.1f} {y:.1f}H{x2:.1f}m{-head:.1f} -12l{head:.1f} 12l{-head:.1f} 12'
	art = f'<path d="{path}" fill="none" stroke="white" stroke-width="12"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{color}" stroke-width="5"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	return art


def growth(x: float, y: float, direction: int = 1) -> str:
	"""Mark a growing 3-prime end with a violet chevron in its extension direction."""
	if direction not in (-1, 1):
		raise ValueError('direction must be -1 or 1')
	start = x - 10 * direction
	end = x + 8 * direction
	head = 7 * direction
	path = f'M{start:.1f} {y:.1f}H{end:.1f}m{-head:.1f} -7l{head:.1f} 7l{-head:.1f} 7'
	art = f'<path d="{path}" fill="none" stroke="white" stroke-width="10"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	art += f'<path d="{path}" fill="none" stroke="{DNA[1]}" stroke-width="4"'
	art += ' stroke-linecap="round" stroke-linejoin="round"/>'
	return art


def fork(x: float, upper: float, lower: float, right: float) -> str:
	"""Join two templates to a grooved parental duplex at a rightward fork."""
	if right < x:
		raise ValueError('right must be at or to the right of the fork')
	if upper >= lower:
		raise ValueError('upper must be above lower')
	center = (upper + lower) / 2
	end = x - 140
	branch_blue = []
	branch_teal = []
	groove = rep.FORK_RADIUS
	for position in range(round(end), round(x) + 1, 4):
		fraction = (position - end) / 140
		# Smoothstep has a horizontal tangent at both ends, matching the flat templates
		# and the phase-zero helix without a visible kink.
		amount = fraction * fraction * (3 - 2 * fraction)
		branch_blue.append((position, upper + (center - groove - upper) * amount))
		branch_teal.append((position, lower + (center + groove - lower) * amount))
	art = '<g>' + _line(branch_blue, BLUE) + _line(branch_teal, TEAL)
	if right > x:
		blue = []
		teal = []
		for position in range(round(x), round(right) + 1, 2):
			angle = math.tau * (position - x) / rep.PITCH
			blue.append((position, rep.CY - (rep.CY - center + rep.RADIUS * math.cos(
				angle + rep.GROOVE_ANGLE))))
			teal.append((position, rep.CY - (rep.CY - center - rep.RADIUS * math.cos(
				angle - rep.GROOVE_ANGLE))))
		# Existing groove-aware layering keeps the nearer teal arcs readable.
		relative_blue = [(position, rep.CY - y) for position, y in blue]
		relative_teal = [(position, rep.CY - y) for position, y in teal]
		art += rep.strands(relative_blue, relative_teal, [(x, right, rep.PITCH)])
	art += '</g>'
	return art
