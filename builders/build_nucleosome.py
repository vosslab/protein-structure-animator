#!/usr/bin/env python3
"""Nucleosome core particle (1AOI)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, _ = structures.load('1AOI', omit=('HOH', 'MN'))
	rules = v.chains([v.TEAL, v.BLUE, v.VIOLET, [.38, .76, .86]] * 2
		+ [v.GOLD, [.92, .36, .16]])
	angles = v.upright(xyz)
	v.render_views(binary, source, xyz, angles, rules, out, 160, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
