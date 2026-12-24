#!/usr/bin/env python3
"""Bacteriophage PM2 outer coat, pseudo-T = 21 dextro (2W0C)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids


CAPSID = capsids.Capsid('2W0C', 'Phage PM2', file_label='PM2', h=4, k=1, pseudo=True, hand='right')


def build(binary: pathlib.Path) -> None:
	# Color P2 trimers by site. Assembly copies complete G at each threefold axis.
	# Gold marks P1 pentameric spikes. Omit the internal P3 and P6 proteins and calcium.
	colors = {
		'ABC': '56A9E7',
		'DEF': 'C985B7',
		'G': '77E1C1',
		'HIJ': '434E96',
		'K': 'FFC760',
	}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
