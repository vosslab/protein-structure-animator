#!/usr/bin/env python3
"""Myoglobin heme pocket (1MBN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, data = structures.load('1MBN')
	rules = [v.paint([.74, .09, .23], residue_name='HEM'), v.paint(v.GOLD, residue_name='OH'),
		v.paint([.4, .72, .88])]
	angles = v.face_site(xyz, data, ('HEM',))
	v.render_views(binary, source, xyz, angles, rules, out, 160, 16, swing=48)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
