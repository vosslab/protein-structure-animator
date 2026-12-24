#!/usr/bin/env python3
"""DNA duplex (1BNA)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1BNA')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	# The two antiparallel strands use author numbers 1-12 and 13-24.
	first_strand, second_strand = range(1, 13), range(13, 25)
	structure.require_positions(first_strand, chain='A')
	structure.require_positions(second_strand, chain='B')
	rules = v.chains([v.BLUE, v.GOLD])
	views = v.orbit(v.upright(structure.xyz), rules, 160)
	for i, view in enumerate(views):
		position = 14 * i / len(views) - 0.5
		highlights = []
		for n, partner in zip(first_strand, reversed(second_strand), strict=True):
			amount = max(0, 1 - abs(position - n) / 1.5)
			if amount:
				for residue, color in ((n, v.BLUE), (partner, v.GOLD)):
					highlights.append(v.paint(v.tint(color, v.ROSE, amount),
						residue_range=v.segment(residue, residue)))
		view.rules = highlights + rules
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
