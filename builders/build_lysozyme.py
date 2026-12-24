#!/usr/bin/env python3
"""Lysozyme cleft (1LYZ)."""

import math
import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1LYZ')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	glu35 = structure.require_component('GLU', number=35)
	asp52 = structure.require_component('ASP', number=52)
	rules = [v.paint(v.ROSE, residue_name='GLU', residue_range=v.segment(35, 35)),
		v.paint(v.GOLD, residue_name='ASP', residue_range=v.segment(52, 52)), v.paint(v.TEAL)]
	angles = v.face_site(structure.xyz, glu35, asp52)
	# Trace an oval around the cleft to see its walls from above and below.
	views = v.orbit(angles, rules, 160, swing=27)
	for i, view in enumerate(views):
		view.angles[1] += -14 + 12 * math.cos(math.tau * i / len(views))
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
