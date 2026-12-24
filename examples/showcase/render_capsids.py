#!/usr/bin/env python3
"""Render the six capsid animations and their synchronized comparison."""

import json
import pathlib

from builders import build_capsid_comparison, build_ccmv, build_douge, build_hk97
from builders import build_nomega, build_rice_dwarf, build_stmv
import protein_animator.cli
import protein_animator.native as native
import protein_animator.capsids as capsids

OUT = native.ROOT / 'output/showcase'


#============================================
def publish_gallery(directory: pathlib.Path, *, capsids_only: bool) -> None:
	"""Place the offline gallery page beside its rendered media."""
	_, axis_frames = build_capsid_comparison.tour_schedule()
	views = []
	for fold, feature in build_capsid_comparison.AXES:
		start = axis_frames[fold]
		views.append({'axis': f'{fold}-fold', 'feature': feature,
			'start': start / capsids.FPS, 'time': (start + capsids.HOLD / 2) / capsids.FPS})
	config = {'capsidsOnly': capsids_only, 'holdDuration': capsids.HOLD / capsids.FPS,
		'symmetryViews': views}
	template = pathlib.Path(__file__).with_name('index.html').read_text(encoding='utf-8')
	name = 'capsids.html' if capsids_only else 'index.html'
	page = template.replace('__SHOWCASE_CONFIG__', json.dumps(config))
	(directory / name).write_text(page, encoding='utf-8')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render individual capsids in order, then assemble the comparison movie."""
	builders = (
		('STMV', build_stmv),
		('CCMV', build_ccmv),
		('N. capensis omega virus', build_nomega),
		('HK97', build_hk97),
		('Phage Douge', build_douge),
		('Rice dwarf virus', build_rice_dwarf),
	)
	for name, builder in builders:
		print(f'Rendering {name} capsid... ', end='', flush=True)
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
