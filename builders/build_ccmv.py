#!/usr/bin/env python3
"""Native cowpea chlorotic mottle virus, T = 3 (1CWP)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids


def build(binary: pathlib.Path) -> None:
	# Color the three quasi-equivalent coat positions D-F. Omit the RNA in chains A-C.
	colors = {'D': '50C6A7', 'E': '60A5EB', 'F': 'F8CE79'}
	capsids.build(binary, '1CWP', colors, 3.7)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
