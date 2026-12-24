#!/usr/bin/env python3
"""Crambin sulfur sites (1CRN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, _ = structures.load('1CRN')
	# One color for each disulfide pair in the deposit's struct_conn table.
	pairs = [(3, 40, v.GOLD), (4, 32, v.ROSE), (16, 26, v.TEAL)]
	sulfurs = [v.paint(color, element='S', residue_range=v.segment(n, n))
		for a, b, color in pairs for n in (a, b)]
	# Smaller display spheres make the two sulfurs in each pair distinguishable.
	for rule in sulfurs:
		rule['radius'] = 1.1
	views = v.orbit(v.upright(xyz, 58), sulfurs + [v.paint(v.VIOLET)], 160)
	for view in views:
		view.reveal = (sulfurs, .78)
	v.render_views(binary, source, xyz, views, out, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
