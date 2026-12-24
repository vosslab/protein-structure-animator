#!/usr/bin/env python3
"""Sputnik virophage exterior, pseudo-T = 27 (3J26)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='3J26',
	name='Sputnik virophage',
	file_label='Sputnik',
	h=3,
	k=3,
	pseudo=True,
	# Each coat color marks a trimer orbit. Assembly copies complete A at global threefolds.
	# Rose marks the modeled minor capsid protein at the pentons.
	colors={
		'A': 'E3D25B',
		'BCD': 'ADE198',
		'EFG': '237C69',
		'HIJ': '5AC5DA',
		'KLM': '708434',
		'N': 'DF6E9E',
	},
	prompt=(
		'Pause at a three-fold face center. '
		'Can you pick out the trimer centered on that axis?'
	),
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
