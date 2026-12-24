#!/usr/bin/env python3
"""Rice dwarf virus P8 outer layer, T = 13 laevo (1UF2)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('1UF2', 'Rice dwarf virus (outer P8)', file_label='Rice_dwarf',
	h=3, k=1, hand='left')


def build(binary: pathlib.Path) -> None:
	# Color the 13 P8 positions in the outer layer. Omit the P3 core and modeled P7 fragment.
	colors = {
		'C': '7141A2',
		'D': 'A26CC3',
		'E': 'D1A6E4',
		'F': '42A9B2',
		'G': '85CCCD',
		'H': '2D6893',
		'I': '528FBC',
		'J': '9FC7DF',
		'K': '418A78',
		'L': '6DB59E',
		'M': 'A6D6BF',
		'N': 'C79B63',
		'O': 'E4C99C',
	}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
