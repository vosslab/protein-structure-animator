#!/usr/bin/env python3
"""Ubiquitin tail (1UBQ)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1UBQ')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	structure.require_positions(range(71, 77), chain='A')
	tail = v.paint(v.GOLD, residue_range=v.segment(71, 76))
	views = v.orbit(v.upright(structure.xyz, 57), [], 160)
	# Trace the first 70 residues in sequence order while keeping the tail gold.
	for i, view in enumerate(views):
		end = 1 + round(69 * v.pulse(i, len(views)))
		view.rules = [tail, v.paint(v.TEAL, residue_range=v.segment(1, end)), v.paint(v.VIOLET)]
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
