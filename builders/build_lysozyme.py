#!/usr/bin/env python3
"""Lysozyme cleft (1LYZ)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, data = structures.load('1LYZ')
	rules = [v.paint(v.ROSE, residue_range=v.segment(i, i)) for i in (35, 52)] + [v.paint(v.TEAL)]
	angles = v.face_site(xyz, data, ('GLU', 'ASP'), ('35', '52'))
	v.render_views(binary, source, xyz, angles, rules, out, 160, 16, swing=48)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
