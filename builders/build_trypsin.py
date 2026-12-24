#!/usr/bin/env python3
"""Trypsin and benzamidine (3PTB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, data = structures.load('3PTB')
	rules = [v.paint(v.ROSE, residue_name='BEN'), v.paint(v.GOLD, residue_name='CA'), v.paint(v.BLUE)]
	angles = v.face_site(xyz, data, ('BEN',))
	# Look into the pocket throughout the swing, including its deepest angle.
	angles[0] += 26
	views = v.orbit(angles, rules, 160, swing=22)
	v.render_views(binary, source, xyz, views, out, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
