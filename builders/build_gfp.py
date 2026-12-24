#!/usr/bin/env python3
"""Green fluorescent protein (1GFL)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('1GFL')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load(chain='A')
	for number, name in enumerate(('SER', 'TYR', 'GLY'), start=65):
		structure.require_component(name, number=number, chain='A')
	core = [v.paint(v.ROSE, residue_range=v.segment(65, 67)),
		v.paint(v.GOLD, residue_range=v.segment(57, 74))]
	rules = core + [v.paint([.29, .76, .39])]
	views = v.orbit(v.upright(structure.xyz, 160), rules, 160)
	# Open a view through the barrel and keep the central segment in register.
	views = v.reveal(views, core, .83, pulsed=True)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
