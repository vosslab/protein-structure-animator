#!/usr/bin/env python3
"""Bacteriophage HK97 mature empty Head II, T = 7 laevo (1OHG)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='1OHG',
	name='HK97 Head II',
	file_label='HK97',
	h=2,
	k=1,
	hand='left',
	# Show the portal-free Head II coat. Labels A-F form hexons, and label G forms pentons.
	colors={
		'A': '8376E4',
		'B': 'A99AF5',
		'C': 'B755A2',
		'D': 'F08E95',
		'E': 'FFD17F',
		'F': '66BCE0',
		'G': 'A2D8E4',
	},
	prompt='How many hexons surround the penton formed by pale cyan G subunits?',
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
