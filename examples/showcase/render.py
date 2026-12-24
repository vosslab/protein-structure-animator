#!/usr/bin/env python3
"""Render the classroom animations and capsid comparison, then assemble the local galleries."""

import shutil

from builders import build_collagen, build_crambin, build_dna, build_gfp
from builders import build_hemoglobin, build_isomerase, build_lysozyme, build_myoglobin
from builders import build_nucleosome, build_trna, build_trypsin, build_ubiquitin
import examples.showcase.render_capsids as render_capsids
import protein_animator.cli
import protein_animator.native as native


def main() -> None:
	binary = protein_animator.cli.renderer(__doc__)
	for builder in (build_hemoglobin, build_collagen, build_dna, build_trna,
		build_lysozyme, build_trypsin, build_myoglobin, build_ubiquitin,
		build_isomerase, build_nucleosome, build_gfp, build_crambin):
		builder.build(binary)
	render_capsids.build(binary)
	render_capsids.publish_gallery(render_capsids.OUT, capsids_only=False)
	shutil.copyfile(native.ROOT / 'examples/quaternary/index.html',
		native.ROOT / 'output/quaternary/index.html')


if __name__ == '__main__':
	main()
