#!/usr/bin/env python3
"""Satellite tobacco mosaic virus, T = 1 (1A34)."""

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid(
	code='1A34',
	name='Satellite tobacco mosaic virus',
	file_label='STMV',
	h=1,
	k=0,
	# One coat position repeats across the shell. Show coat A and omit the internal RNA.
	colors={'A': 'F78378'},
	radius=2.95,
	prompt='Can you trace five copies of the single coat position around a vertex?',
)


if __name__ == '__main__':
	capsids.build(protein_animator.cli.renderer(__doc__), CAPSID)
