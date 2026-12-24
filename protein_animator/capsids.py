"""Render synchronized symmetry tours of reviewed icosahedral coat selections."""

import pathlib

import protein_animator.views as views
import protein_animator.icosahedral as icosahedral
import protein_animator.capsid_shell as capsid_shell

FPS = 20
HOLD = 32
TURNS = (50, 34, 60)


#============================================
def build(binary: pathlib.Path, code: str, colors: dict[str, str], radius: float) -> None:
	"""Draw model 1 C-alpha sites from assembly 1. Each color key is one coat position."""
	shell = capsid_shell.load(code, ''.join(colors))
	rules = []
	for chains, color in colors.items():
		rgb = [value / 255 for value in bytes.fromhex(color)]
		for chain in chains:
			selector = {'chain': {'namespace': 'label', 'id': chain}, 'kind': 'polymer',
				'atom_name': 'CA'}
			rules.append({'selector': selector, 'color': rgb, 'radius': radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	poses = icosahedral.tour(shell.rotations, HOLD, TURNS)
	axis_frames = {}
	for i, (_, fold) in enumerate(poses):
		if fold is not None:
			axis_frames.setdefault(str(fold), i)
	frames = [views.View(angles, rules) for angles, _ in poses]
	# Leave 30 pixels for outlines and keep all visible surfaces behind the clipping plane.
	extent = shell.radius + radius
	framing = (shell.center, 290 / extent, extent + 1)
	selection = {'selected_atoms': len(shell.rotations) * sum(shell.counts.values()),
		'asu_counts': shell.counts, 'T': len(colors), 'center': shell.center.tolist(),
		'axis_frames': axis_frames}
	out = views.ROOT / 'output/showcase' / code
	views.render_framed_views(binary, shell.source, frames, out, FPS, framing,
		selection=selection, assembly='1')
