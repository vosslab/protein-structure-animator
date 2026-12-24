#!/usr/bin/env python3
"""Bacteriophage HK97 mature empty Head II, T = 7 laevo (1OHG)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('1OHG', 'HK97 Head II', file_label='HK97', h=2, k=1, hand='left')


def build(binary: pathlib.Path) -> None:
	# Show the portal-free Head II coat. Labels A-F form hexons, and label G forms pentons.
	colors = {
		'A': '8376E4',
		'B': 'A99AF5',
		'C': 'B755A2',
		'D': 'F08E95',
		'E': 'FFD17F',
		'F': '66BCE0',
		'G': 'A2D8E4',
	}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
