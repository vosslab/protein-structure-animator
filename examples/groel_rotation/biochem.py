#!/usr/bin/env python3
"""Render the two-tone GroEL rotation used in the biochemistry course."""

import os
import pathlib
import argparse
import subprocess

import protein_animator.groel as groel
import protein_animator.native as native
import protein_animator.delivery as delivery


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('--illustrate', type=pathlib.Path, required=True,
		help='Path to the native Rust illustrate executable')
	root = native.ROOT
	binary = parser.parse_args().illustrate.resolve()
	if not binary.is_file() or not os.access(binary, os.X_OK):
		parser.error(f'Native renderer not found or not executable: {binary}')
	source = root / 'output/inputs/1oel_assembly1.cif'
	if not source.is_file():
		parser.error('Run bash examples/download_inputs.sh before rendering')
	template_path = pathlib.Path(__file__).with_name('oxillustrate.json')
	# Keep the two deposited heptamer rings visibly distinct.
	gold = [[.82, .43, .15], [.92, .55, .20], [.98, .67, .29], [.78, .36, .13],
		[.88, .48, .18], [.96, .60, .24], [.84, .53, .28]]
	blue = [[.12, .48, .66], [.16, .58, .75], [.22, .67, .80], [.12, .42, .60],
		[.18, .53, .70], [.25, .62, .77], [.19, .49, .68]]
	rules = [
		{'selector': {'chain': {'namespace': 'author', 'id': chain}}, 'color': color}
		for index, base in enumerate('ABCDEFG')
		for chain, color in ((base, gold[index]), (f'{base}-2', blue[index]))
	]
	output = root / 'output/biochem_groel'
	frame_count, fps = 500, 25
	record = groel.render_rotation(binary, source, template_path, output,
		frame_count=frame_count, fps=fps, atom_rules=rules)
	frames = output / 'frames'
	delivery.check_frames(frames, frame_count)
	subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
		'-framerate', str(fps), '-i', str(frames / 'frame_%03d.png'),
		'-c:v', 'libwebp_anim', '-lossless', '0', '-quality', '82', '-loop', '0',
		str(output / 'animation.webp')], check=True)
	delivery.publish_render(output, record)
	print(f'Encoded {output / "animation.webp"}', flush=True)


if __name__ == '__main__':
	main()
