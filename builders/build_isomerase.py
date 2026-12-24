#!/usr/bin/env python3
"""Triose phosphate isomerase dimer (1TIM)."""

import math
import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1TIM')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	structure.require_chains('AB')
	rules = v.chains([v.TEAL, v.VIOLET])
	views = v.orbit(v.upright(structure.xyz, 24), rules, 160, swing=45)
	# Alternate which subunit stays opaque to expose the same interface from both sides.
	for i, view in enumerate(views):
		phase = math.sin(math.tau * i / len(views))
		chain = rules[0] if phase > 0 else rules[1]
		view.reveal = ([chain], .82 * phase ** 2)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
