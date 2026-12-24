#!/usr/bin/env python3
"""Nucleosome core particle (1AOI)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1AOI')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load(omit=('HOH', 'MN'))
	structure.require_chains('ABCDEFGHIJ')
	rules = v.chains([v.TEAL, v.BLUE, v.VIOLET, [.38, .76, .86]] * 2
		+ [v.GOLD, [.92, .36, .16]])
	# Start broadside, then tip the DNA spool until the two gyres separate in profile.
	angles = v.upright(structure.xyz, 8)
	views = v.return_views(angles, [angles[0] + 94, *angles[1:]], rules, 160)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
