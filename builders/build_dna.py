#!/usr/bin/env python3
"""DNA duplex (1BNA)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CODE = '1BNA'


def build(binary: pathlib.Path) -> None:
	structure = structures.load(CODE)
	rules = v.chains([v.BLUE, v.GOLD])
	views = v.orbit(v.upright(structure.xyz), rules, 160)
	# The two antiparallel strands use author numbers 1-12 and 13-24.
	for i, view in enumerate(views):
		position = 14 * i / len(views) - 0.5
		highlights = []
		for n in range(1, 13):
			amount = max(0, 1 - abs(position - n) / 1.5)
			if amount:
				for residue, color in ((n, v.BLUE), (25 - n, v.GOLD)):
					highlights.append(v.paint(v.tint(color, v.ROSE, amount),
						residue_range=v.segment(residue, residue)))
		view.rules = highlights + rules
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
