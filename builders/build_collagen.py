#!/usr/bin/env python3
"""Collagen-like triple helix (1BKV)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CODE = '1BKV'
DIRECT = True


def build(binary: pathlib.Path) -> None:
	structure = structures.load(CODE, omit=('HOH', 'ACY'), direct=DIRECT)
	structure.require_component('HYP')
	colors = [[.13, .63, .65], [.98, .58, .16], [.56, .40, .80]]
	rules = v.chains(colors)
	views = v.orbit(v.upright(structure.xyz, 0), rules, 300)
	# Mark the hydroxyprolines across all three chains midway through the turn.
	for i, view in enumerate(views):
		amount = v.pulse(i, len(views))
		highlights = v.chains([v.tint(color, v.ROSE, amount) for color in colors])
		for rule in highlights:
			rule['selector']['residue_name'] = 'HYP'
		view.rules = highlights + rules
	v.render_views(binary, structure, views, 20)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
