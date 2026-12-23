#!/usr/bin/env python3
"""Render the two-tone GroEL rotation used in the biochemistry course."""

import argparse
import json
import pathlib
import subprocess

import numpy

from protein_animator.groel import input_coordinates
from protein_animator.native import fixed_framing, restore_canvas, rotated, sha256
import protein_animator.delivery as delivery


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('--illustrate', type=pathlib.Path, required=True,
		help='Path to the native Rust illustrate executable')
	root = pathlib.Path(__file__).resolve().parents[2]
	binary = parser.parse_args().illustrate.resolve()
	if not binary.is_file():
		parser.error(f'Native renderer not found: {binary}')
	source = root / 'output/inputs/1oel_assembly1.cif'
	if not source.is_file():
		parser.error('Run bash examples/download_inputs.sh before rendering')
	template_path = pathlib.Path(__file__).with_name('oxillustrate.json')
	template = json.loads(template_path.read_text())
	# Keep the two deposited heptamer rings visibly distinct, with each subunit
	# shaded individually while retaining the canonical scene's outline settings.
	gold = [[.82,.43,.15],[.92,.55,.20],[.98,.67,.29],[.78,.36,.13],
		[.88,.48,.18],[.96,.60,.24],[.84,.53,.28]]
	blue = [[.12,.48,.66],[.16,.58,.75],[.22,.67,.80],[.12,.42,.60],
		[.18,.53,.70],[.25,.62,.77],[.19,.49,.68]]
	template['atom_rules'] = [
		{'selector': {'chain': {'namespace': 'author', 'id': chain}}, 'color': color}
		for index, base in enumerate('ABCDEFG')
		for chain, color in ((base, gold[index]), (base + '-2', blue[index]))
	]
	coordinates, counts = input_coordinates(source)
	origin, scale, depth = fixed_framing(coordinates)
	output = root / 'output/biochem_groel'
	frames, scenes = output / 'frames', output / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(parents=True, exist_ok=True)
	frame_count = 500
	for index in range(frame_count):
		scene = dict(template)
		orientation = list(template['orientation'])
		orientation[0] += 360 * index / frame_count
		scene['orientation'] = orientation
		center = rotated(origin, orientation) + numpy.array([0, 0, depth])
		scene['framing'] = {'center': center.tolist(), 'scale': scale, 'margin': 30}
		scene_path = scenes / f'frame_{index:03d}.json'
		frame_path = frames / f'frame_{index:03d}.png'
		bounds_path = scenes / f'frame_{index:03d}_bounds.json'
		scene_path.write_text(json.dumps(scene, indent=2) + '\n')
		subprocess.run([str(binary), str(source), '--scene', str(scene_path),
			'--output', str(frame_path), '--metadata', str(bounds_path)], check=True)
		restore_canvas(frame_path, bounds_path, alpha=False)
		print(f'Rendered {index + 1}/{frame_count}', flush=True)
	width, height = delivery.check_frames(frames, frame_count)
	subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
		'-framerate', '25', '-i', str(frames / 'frame_%03d.png'),
		'-c:v', 'libwebp_anim', '-lossless', '0', '-quality', '82', '-loop', '0',
		str(output / 'animation.webp')], check=True)
	(output / 'render.json').write_text(json.dumps({
		'input_sha256': sha256(source), 'template_sha256': sha256(template_path),
		'executable_sha256': sha256(binary), 'counts': counts, 'frames': frame_count,
		'fps': 25, 'seconds': frame_count / 25, 'dimensions': [width, height],
		'motion': 'rigid viewpoint rotation; no conformational change or measured kinetics',
	}, indent=2) + '\n')
	print(f'Encoded {output / "animation.webp"}', flush=True)


if __name__ == '__main__':
	main()
