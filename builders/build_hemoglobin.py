#!/usr/bin/env python3
"""Deoxyhemoglobin (2HHB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


def build(binary: pathlib.Path) -> None:
	omit = ('HOH', 'PO4')
	source, out, xyz, _ = structures.load('2HHB', omit, direct=True)
	rules = [v.paint([.68, .12, .23], residue_name='HEM')]
	rules.extend({'selector': {'residue_name': name}, 'omit': True} for name in omit)
	rules.extend(v.chains([[.19, .53, .76], [.94, .63, .18], [.35, .73, .9], [.78, .42, .09]]))
	angles = [90, 0, 90]
	v.render_views(binary, source, xyz, angles, rules, out, 300, 20)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
