#!/usr/bin/env python3
"""Ubiquitin tail (1UBQ)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, _ = structures.load('1UBQ')
	rules = [v.paint(v.GOLD, residue_range=v.segment(71, 76)), v.paint(v.VIOLET)]
	angles = v.upright(xyz)
	v.render_views(binary, source, xyz, angles, rules, out, 160, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
