#!/usr/bin/env python3
"""Satellite tobacco mosaic virus, T = 1 (1A34)."""

import pathlib

import protein_animator.cli
import protein_animator.capsids as capsids


def build(binary: pathlib.Path) -> None:
	# One coat position repeats across the shell. Show coat A and omit the internal RNA.
	capsids.build(binary, '1A34', {'A': 'F78378'}, 2.95)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
