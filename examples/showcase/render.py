#!/usr/bin/env python3
"""Build the collection or run individual molecular builders by name."""

import argparse
import pathlib
import protein_animator.native as native
import shutil

import builders.build_hemoglobin as hemoglobin
import builders.build_collagen as collagen
import builders.build_dna as dna
import builders.build_trna as trna
import builders.build_lysozyme as lysozyme
import builders.build_trypsin as trypsin
import builders.build_myoglobin as myoglobin
import builders.build_ubiquitin as ubiquitin
import builders.build_isomerase as isomerase
import builders.build_nucleosome as nucleosome
import builders.build_gfp as gfp
import builders.build_crambin as crambin

BUILDERS = {
	'hemoglobin': hemoglobin.build,
	'collagen': collagen.build,
	'dna': dna.build,
	'trna': trna.build,
	'lysozyme': lysozyme.build,
	'trypsin': trypsin.build,
	'myoglobin': myoglobin.build,
	'ubiquitin': ubiquitin.build,
	'isomerase': isomerase.build,
	'nucleosome': nucleosome.build,
	'gfp': gfp.build,
	'crambin': crambin.build,
}


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('--illustrate', type=pathlib.Path, required=True)
	parser.add_argument('names', nargs='*', help=', '.join(BUILDERS))
	args = parser.parse_args()
	names = args.names or list(BUILDERS)
	if set(names) - BUILDERS.keys():
		parser.error('Choose from ' + ', '.join(BUILDERS))
	for name in names:
		BUILDERS[name](args.illustrate.resolve())
	root = native.ROOT
	for group in ('quaternary', 'showcase'):
		out = root / 'output' / group
		needed = 2 if group == 'quaternary' else 10
		if len(list(out.glob('*/animation.mp4'))) >= needed:
			shutil.copyfile(root / 'examples' / group / 'index.html', out / 'index.html')


if __name__ == '__main__':
	main()
