#!/usr/bin/env python3
"""Nudaurelia capensis omega virus, T = 4 (1OHF)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('1OHF', 'Nudaurelia omega virus', file_label='Nudaurelia_omega', h=2, k=0)


def build(binary: pathlib.Path) -> None:
	# Each of four coat positions pairs a beta chain with its cleaved internal gamma fragment.
	colors = {'AB': 'EC836D', 'CD': 'F3BC56', 'EF': '8D78DF', 'GH': '5BB6DC'}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
