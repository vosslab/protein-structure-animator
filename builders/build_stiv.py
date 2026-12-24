#!/usr/bin/env python3
"""Sulfolobus turreted icosahedral virus, pseudo-T = 31 dextro (3J31)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='3J31',
	name='Turreted virus STIV',
	file_label='STIV',
	h=5,
	k=1,
	pseudo=True,
	hand='right',
	# Color the five B345 trimer sites. Mint marks the A223 base and teal the C381 turret.
	# Omit the internal A55 fragment in label chain B.
	colors={
		'CDE': 'EA9DAA',
		'FGH': 'A45F63',
		'IJK': 'F2CB68',
		'LMN': 'D28057',
		'OPQ': 'BD9DD0',
		'A': '8DEFD5',
		'R': '197686',
	},
	prompt=(
		'Pause at a three-fold face center. '
		'Can you see the three trimers around the central gap?'
	),
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
