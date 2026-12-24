#!/usr/bin/env python3
"""Render a rigid full-turn GroEL view with the native oxillustrate CLI."""

# Standard Library
import os
import pathlib
import argparse

# Local modules
import protein_animator.groel as groel
import protein_animator.native as native
import protein_animator.delivery as delivery


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	root = native.ROOT
	parser.add_argument('-i', '--illustrate', type=pathlib.Path,
		default=root.parent / 'goodsell-oxillustrate-rs/target/release/illustrate')
	parser.add_argument('-a', '--alpha', dest='alpha', action='store_true',
		help='Render transparent presentation frames in output/groel_rotation_alpha')
	args = parser.parse_args()
	binary = args.illustrate.resolve()
	if not binary.is_file() or not os.access(binary, os.X_OK):
		parser.error(f'Build the native executable with cargo build --release: {binary}')
	source = root / 'output/inputs/1oel_assembly1.cif'
	if not source.is_file():
		parser.error('Run bash examples/download_inputs.sh before rendering')
	template_path = pathlib.Path(__file__).with_name('oxillustrate.json')
	output_name = 'groel_rotation_alpha' if args.alpha else 'groel_rotation_oxillustrate'
	output = root / 'output' / output_name
	record = groel.render_rotation(binary, source, template_path, output,
		frame_count=125, fps=25, alpha=args.alpha)
	delivery.publish_render(output, record)


if __name__ == '__main__':
	main()
