#!/usr/bin/env python3
"""Mycobacteriophage Douge genome-free gp8 shell, T = 9 (8ZDI)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='8ZDI',
	name='Phage Douge',
	file_label='Douge',
	h=3,
	k=0,
	# Gold marks label A at each penton in the symmetric genome-free gp8 deposit.
	colors={
		'A': 'F6BD53',
		'B': '9CDBC1',
		'C': '2D7589',
		'D': '63CBCD',
		'E': '3B9B99',
		'F': 'A5DDDF',
		'G': 'EAB59F',
		'H': '557E9C',
		'I': '61B59E',
	},
	radius=3.8,
	prompt=(
		'Find the gold A subunits at a vertex. '
		'How does the pattern change toward a face center?'
	),
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
