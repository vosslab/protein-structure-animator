#!/usr/bin/env python3
"""Native cowpea chlorotic mottle virus, T = 3 (1CWP)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='1CWP',
	name='Cowpea chlorotic mottle virus',
	file_label='CCMV',
	h=1,
	k=1,
	# Color the three quasi-equivalent coat positions D-F. Omit the RNA in chains A-C.
	colors={'D': '50C6A7', 'E': '60A5EB', 'F': 'F8CE79'},
	prompt=(
		'Compare the vertex with the face center. '
		'Which colors repeat around the three-fold axis?'
	),
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
