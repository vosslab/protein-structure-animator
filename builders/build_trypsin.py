#!/usr/bin/env python3
"""Trypsin and benzamidine (3PTB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('3PTB')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	benzamidine = structure.require_component('BEN')
	structure.require_component('CA', element='CA')
	structure.require_chains('A')
	rules = [v.paint(v.ROSE, residue_name='BEN'), v.paint(v.GOLD, residue_name='CA'), v.paint(v.BLUE)]
	angles = v.face_site(structure.xyz, benzamidine)
	# Look into the pocket throughout the swing, including its deepest angle.
	angles[0] += 26
	views = v.orbit(angles, rules, 160, swing=22)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
