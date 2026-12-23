#!/usr/bin/env python3
"""Collagen-like triple helix (1BKV)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	omit = ('HOH', 'ACY')
	source, out, xyz, _ = structures.load('1BKV', omit, direct=True)
	rules = [{'selector': {'residue_name': name}, 'omit': True} for name in omit]
	rules.extend(v.chains([[.13, .63, .65], [.98, .58, .16], [.56, .40, .80]]))
	angles = v.upright(xyz, 0)
	v.render_views(binary, source, xyz, angles, rules, out, 300, 20)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
