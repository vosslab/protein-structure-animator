#!/usr/bin/env python3
"""Phenylalanine tRNA (1EHZ)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1EHZ')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load(omit=('HOH', 'MG', 'MN'))
	for number, name in enumerate(('OMG', 'A', 'A'), start=34):
		structure.require_component(name, number=number, chain='A')
	for number, name in enumerate(('C', 'C', 'A'), start=74):
		structure.require_component(name, number=number, chain='A')
	rules = [v.paint(v.GOLD, residue_range=v.segment(74, 76)),
		v.paint(v.ROSE, residue_range=v.segment(34, 36)), v.paint(v.TEAL)]
	# Face the plane of the L, with the anticodon to the right and CCA above.
	views = v.orbit([114, -34, -42], rules, 160, swing=62)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
