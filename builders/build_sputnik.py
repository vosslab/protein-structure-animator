#!/usr/bin/env python3
"""Sputnik virophage exterior, pseudo-T = 27 (3J26)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids


CAPSID = capsids.Capsid('3J26', 'Sputnik virophage', file_label='Sputnik', h=3, k=3, pseudo=True)


def build(binary: pathlib.Path) -> None:
	# Each coat color marks a trimer orbit. Assembly copies complete A at global threefolds.
	# Rose marks the modeled minor capsid protein at the pentons.
	colors = {
		'A': 'E3D25B',
		'BCD': 'ADE198',
		'EFG': '237C69',
		'HIJ': '5AC5DA',
		'KLM': '708434',
		'N': 'DF6E9E',
	}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
