#!/usr/bin/env python3
"""Myoglobin heme pocket (1MBN)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1MBN')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	structure.require_component('HEM', element='FE')
	structure.require_chains('A')
	heme = [v.paint(v.GOLD, element='FE'), v.paint([.74, .09, .23], residue_name='HEM')]
	rules = heme + [v.paint(v.TEAL, residue_name='OH'), v.paint([.4, .72, .88])]
	pocket = v.face_site(structure.xyz, structure.require_component('HEM'))
	# The plane of the four porphyrin nitrogens in 1MBN faces us at this angle.
	face = [21.8, -251.3, 0]
	views = v.return_views(pocket, face, rules, 160)
	views = v.reveal(views, heme, .86, pulsed=True)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
