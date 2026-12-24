#!/usr/bin/env python3
"""Mycobacteriophage Douge genome-free gp8 shell, T = 9 (8ZDI)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('8ZDI', 'Phage Douge', file_label='Douge', h=3, k=0)


def build(binary: pathlib.Path) -> None:
	# Gold marks label A at each penton in the symmetric genome-free gp8 deposit.
	colors = {
		'A': 'F6BD53',
		'B': '9CDBC1',
		'C': '2D7589',
		'D': '63CBCD',
		'E': '3B9B99',
		'F': 'A5DDDF',
		'G': 'EAB59F',
		'H': '557E9C',
		'I': '61B59E',
	}
	capsids.build(binary, CAPSID, colors, 3.8)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
