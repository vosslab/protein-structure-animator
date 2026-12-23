#!/usr/bin/env python3
"""Crambin sulfur sites (1CRN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, _ = structures.load('1CRN')
	rules = [v.paint(v.GOLD, element='S'), v.paint(v.VIOLET)]
	angles = v.upright(xyz)
	v.render_views(binary, source, xyz, angles, rules, out, 160, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
