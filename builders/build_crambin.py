#!/usr/bin/env python3
"""Crambin sulfur sites (1CRN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1CRN')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	# One color for each disulfide pair in the deposit's struct_conn table.
	pairs = [(3, 40, v.GOLD), (4, 32, v.ROSE), (16, 26, v.TEAL)]
	structure.require_positions((number for first, second, _ in pairs for number in (first, second)),
		chain='A', element='S')
	# Smaller display spheres make the two sulfurs in each pair distinguishable.
	sulfurs = [v.paint(color, radius=1.1, element='S', residue_range=v.segment(n, n))
		for a, b, color in pairs for n in (a, b)]
	views = v.orbit(v.upright(structure.xyz, 58), sulfurs + [v.paint(v.VIOLET)], 160)
	views = v.reveal(views, sulfurs, .78)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
