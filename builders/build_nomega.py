#!/usr/bin/env python3
"""Nudaurelia capensis omega virus, T = 4 (1OHF)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='1OHF',
	name='Nudaurelia omega virus',
	file_label='Nudaurelia_omega',
	h=2,
	k=0,
	# Each of four coat positions pairs a beta chain with its cleaved internal gamma fragment.
	colors={'AB': 'EC836D', 'CD': 'F3BC56', 'EF': '8D78DF', 'GH': '5BB6DC'},
	prompt=(
		'Each cleaved fragment shares its coat subunit color. '
		'Which color forms the five-fold ring?'
	),
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
