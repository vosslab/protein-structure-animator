#!/usr/bin/env python3
"""Bacteriophage PM2 outer coat, pseudo-T = 21 dextro (2W0C)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='2W0C',
	name='Phage PM2',
	file_label='PM2',
	h=4,
	k=1,
	pseudo=True,
	hand='right',
	# Color P2 trimers by site. Assembly copies complete G at each threefold axis.
	# Gold marks P1 pentameric spikes. Omit the internal P3 and P6 proteins and calcium.
	colors={
		'ABC': '56A9E7',
		'DEF': 'C985B7',
		'G': '77E1C1',
		'HIJ': '434E96',
		'K': 'FFC760',
	},
	prompt='Find a gold P1 spike at a five-fold vertex. How does it rise above the P2 coat?',
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
