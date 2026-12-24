#!/usr/bin/env python3
"""Deoxyhemoglobin (2HHB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('2HHB', direct=True)


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load(omit=('HOH', 'PO4'))
	for chain in 'ABCD':
		structure.require_component('HEM', chain=chain)
	structure.require_chains('ABCD')
	rules = [v.paint([.68, .12, .23], residue_name='HEM')]
	rules.extend(v.chains([[.19, .53, .76], [.94, .63, .18], [.35, .73, .9], [.78, .42, .09]]))
	# Keep the 15-second turn and all four chains in a compact loop.
	views = v.orbit([90, 0, 90], rules, 150)
	v.render_views(binary, structure, views, 10)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
