#!/usr/bin/env python3
"""Render the capsid animations and their synchronized comparison."""

import json
import pathlib

from builders import build_capsid_comparison
import protein_animator.cli
import protein_animator.native as native
import protein_animator.capsids as capsids

OUT = native.ROOT / 'output/showcase'
PROMPTS = {
	'1A34': 'Can you trace five copies of the single coat position around a vertex?',
	'1CWP': 'Compare the vertex with the face center. Which colors repeat around the three-fold axis?',
	'1OHF': 'Each cleaved fragment shares its coat subunit color. Which color forms the five-fold ring?',
	'1OHG': 'How many hexons surround the penton formed by pale cyan G subunits?',
	'8ZDI': 'Find the gold A subunits at a vertex. How does the pattern change toward a face center?',
	'1UF2': 'The outer shell consists of P8 trimers. How do their colors repeat around a face center?',
	'2W0C': 'Find a gold P1 spike at a five-fold vertex. How does it rise above the P2 coat?',
	'3J26': 'Pause at a three-fold face center. Can you pick out the trimer centered on that axis?',
	'3J31': 'Pause at a three-fold face center. Can you see the three trimers around the central gap?',
}


#============================================
def publish_gallery(directory: pathlib.Path, *, capsids_only: bool) -> None:
	"""Place the offline gallery page beside its rendered media."""
	_, axis_frames = build_capsid_comparison.tour_schedule()
	views = []
	for fold, feature in build_capsid_comparison.AXES:
		start = axis_frames[fold]
		views.append({'axis': f'{fold}-fold', 'feature': feature,
			'start': start / capsids.FPS, 'time': (start + capsids.HOLD / 2) / capsids.FPS})
	capsid_cards = []
	for builder in build_capsid_comparison.TOURS:
		capsid = builder.CAPSID
		capsid_cards.append({
			'code': capsid.code, 'name': capsid.name, 'h': capsid.h, 'k': capsid.k,
			'latticeClass': capsid.lattice_class, 'classLabel': capsid.class_label,
			'label': capsid.label, 'prompt': PROMPTS[capsid.code],
			'mediaPath': capsid.media_path.as_posix(),
		})
	config = {'capsidsOnly': capsids_only, 'holdDuration': capsids.HOLD / capsids.FPS,
		'symmetryViews': views, 'capsidCards': capsid_cards}
	template = pathlib.Path(__file__).with_name('index.html').read_text(encoding='utf-8')
	name = 'capsids.html' if capsids_only else 'index.html'
	page = template.replace('__SHOWCASE_CONFIG__', json.dumps(config))
	(directory / name).write_text(page, encoding='utf-8')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render individual capsids in order, then assemble the comparison movie."""
	for builder in build_capsid_comparison.TOURS:
		print(f'Rendering {builder.CAPSID.name} capsid... ', end='', flush=True)
		builder.build(binary)
		print('done', flush=True)
	print('Rendering synchronized capsid comparison... ', end='', flush=True)
	build_capsid_comparison.build()
	print('done', flush=True)
	publish_gallery(OUT, capsids_only=True)


#============================================
def main() -> None:
	"""Render the capsid gallery using the native Rust renderer."""
	binary = protein_animator.cli.renderer(__doc__)
	build(binary)


if __name__ == '__main__':
	main()
