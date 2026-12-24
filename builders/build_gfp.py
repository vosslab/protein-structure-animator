#!/usr/bin/env python3
"""Green fluorescent protein (1GFL)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, _ = structures.load('1GFL', chain='A')
	core = [v.paint(v.ROSE, residue_range=v.segment(65, 67)),
		v.paint(v.GOLD, residue_range=v.segment(57, 74))]
	rules = core + [v.paint([.29, .76, .39])]
	views = v.orbit(v.upright(xyz, 160), rules, 160)
	for i, view in enumerate(views):
		# Open a view through the barrel and keep the central segment in register.
		amount = .83 * v.pulse(i, len(views))
		view.reveal = (core, amount)
	v.render_views(binary, source, xyz, views, out, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
