#!/usr/bin/env python3
"""Render a rigid full-turn GroEL view with the native oxillustrate CLI."""

# Standard Library
import os
import json
import time
import pathlib
import argparse
import subprocess

# PIP3 modules
import numpy
from protein_animator.groel import input_coordinates

from protein_animator.native import fixed_framing, rotated, restore_canvas, sha256


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	root = pathlib.Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'],
		cwd=pathlib.Path(__file__).resolve().parent, text=True).strip())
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
	coordinates, counts = input_coordinates(source)
	input_hash, binary_hash = sha256(source), sha256(binary)
	origin, scale, depth = fixed_framing(coordinates)
	template_path = pathlib.Path(__file__).with_name('oxillustrate.json')
	template = json.loads(template_path.read_text())
	if args.alpha:
		template['background'] = None
	# ASVS 5.3.2: all generated names are fixed, repository-owned output paths.
	output_name = 'groel_rotation_alpha' if args.alpha else 'groel_rotation_oxillustrate'
	output = root / 'output' / output_name
	frames, scenes = output / 'frames', output / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(exist_ok=True)
	expected = {f'frame_{i:03d}.png' for i in range(125)}
	if any(path.name not in expected for path in frames.glob('frame_*.png')):
		raise ValueError('Stale extra PNG frames: inspect the dedicated frames directory')
	started = time.monotonic()
	with (output / 'illustrate.log').open('w') as log:
		for index in range(125):
			scene = dict(template)
			orientation = list(template['orientation'])
			# Native x is the vertical raster axis; rotate about that fixed view axis.
			orientation[0] += 360 * index / 125
			scene['orientation'] = orientation
			center = rotated(origin, orientation) + numpy.array([0, 0, depth])
			scene['framing'] = {'center': center.tolist(), 'scale': scale, 'margin': 30}
			scene_path = scenes / f'frame_{index:03d}.json'
			scene_path.write_text(json.dumps(scene, indent=2) + '\n')
			frame_path = frames / f'frame_{index:03d}.png'
			bounds_path = scenes / f'frame_{index:03d}_bounds.json'
			# ASVS 1.2.5: native command and paths are separate argv entries, never shell text.
			subprocess.run([str(binary), str(source), '--scene', str(scene_path),
				'--output', str(frame_path), '--metadata', str(bounds_path)],
				check=True, stdout=log, stderr=log)
			restore_canvas(frame_path, bounds_path, args.alpha)
			print(f'Rendered {index + 1}/125', flush=True)
	if sha256(source) != input_hash or sha256(binary) != binary_hash:
		raise ValueError('Input or renderer changed during rendering; repeat with stable files')
	metadata = {'input': str(source.relative_to(root)), 'input_sha256': input_hash,
		'executable': str(binary), 'executable_sha256': binary_hash,
		'version': subprocess.check_output([str(binary), '--version'], text=True).strip(),
		'template_sha256': sha256(template_path), 'counts': counts, 'frames': 125,
		'fps': 25, 'seconds': 5, 'dimensions': [640, 640],
		'transparent_background': args.alpha,
		'motion': 'rigid viewpoint rotation; no conformational change or measured kinetics',
		'origin_angstrom': origin.tolist(), 'scale_pixels_per_angstrom': scale,
		'depth_angstrom': depth, 'wall_seconds': time.monotonic() - started}
	(output / 'render.json').write_text(json.dumps(metadata, indent=2) + '\n')


if __name__ == '__main__':
	main()
