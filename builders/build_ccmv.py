#!/usr/bin/env python3
"""Native cowpea chlorotic mottle virus, T = 3 (1CWP)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('1CWP', 'Cowpea chlorotic mottle virus', file_label='CCMV', h=1, k=1)


def build(binary: pathlib.Path) -> None:
	# Color the three quasi-equivalent coat positions D-F. Omit the RNA in chains A-C.
	colors = {'D': '50C6A7', 'E': '60A5EB', 'F': 'F8CE79'}
	capsids.build(binary, CAPSID, colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
