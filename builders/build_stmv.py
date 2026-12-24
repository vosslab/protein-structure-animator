#!/usr/bin/env python3
"""Satellite tobacco mosaic virus, T = 1 (1A34)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids

CAPSID = capsids.Capsid('1A34', 'Satellite tobacco mosaic virus', file_label='STMV', h=1, k=0)


def build(binary: pathlib.Path) -> None:
	# One coat position repeats across the shell. Show coat A and omit the internal RNA.
	capsids.build(binary, CAPSID, {'A': 'F78378'}, 2.95)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
