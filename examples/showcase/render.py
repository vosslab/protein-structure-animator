#!/usr/bin/env python3
"""Render the classroom animations and capsid comparison, then assemble the local galleries."""

import shutil

import builders.molecule_catalog as molecule_catalog
import examples.showcase.render_capsids as render_capsids
import protein_animator.cli
import protein_animator.capsids as capsids
import protein_animator.native as native


def main() -> None:
	binary = protein_animator.cli.renderer(__doc__)
	for molecule in molecule_catalog.MOLECULES:
		molecule.build(binary)
	render_capsids.build(binary)
	render_capsids.publish_gallery(capsids.OUT, capsids_only=False)
	shutil.copyfile(native.ROOT / 'examples/quaternary/index.html',
		native.ROOT / 'output/quaternary/index.html')


if __name__ == '__main__':
	main()
