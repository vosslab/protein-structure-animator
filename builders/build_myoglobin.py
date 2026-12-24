#!/usr/bin/env python3
"""Myoglobin heme pocket (1MBN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	source, out, xyz, data = structures.load('1MBN')
	heme = [v.paint(v.GOLD, element='FE'), v.paint([.74, .09, .23], residue_name='HEM')]
	rules = heme + [v.paint(v.TEAL, residue_name='OH'), v.paint([.4, .72, .88])]
	pocket = v.face_site(xyz, data, ('HEM',))
	# The plane of the four porphyrin nitrogens in 1MBN faces us at this angle.
	face = [21.8, -251.3, 0]
	views = []
	for i in range(160):
		amount = v.pulse(i, 160)
		angles = [a + amount * (b - a) for a, b in zip(pocket, face)]
		views.append(v.View(angles, rules, (heme, .86 * amount)))
	v.render_views(binary, source, xyz, views, out, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
