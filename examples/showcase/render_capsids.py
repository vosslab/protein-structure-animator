#!/usr/bin/env python3
"""Render the capsid animations and their synchronized comparison."""

import os
import json
import pathlib

from builders import build_capsid_comparison
import builders.capsid_catalog as capsid_catalog
import builders.molecule_catalog as molecule_catalog
import protein_animator.cli
import protein_animator.capsids as capsids


#============================================
def publish_gallery(directory: pathlib.Path, *, capsids_only: bool) -> None:
	"""Place the offline gallery page beside its rendered media."""
	tour = capsids.TOUR
	views = []
	for fold, start in tour.starts.items():
		views.append({'axis': f'{fold}-fold', 'feature': capsids.AXIS_FEATURES[fold],
			'start': start / tour.fps, 'time': (start + tour.hold_frames / 2) / tour.fps})
	capsid_cards = []
	for capsid in capsid_catalog.CAPSIDS:
		capsid_cards.append({
			'code': capsid.code, 'name': capsid.name, 'h': capsid.h, 'k': capsid.k,
			'latticeClass': capsid.lattice_class, 'classLabel': capsid.class_label,
			'label': capsid.label, 'prompt': capsid.prompt,
			'mediaPath': capsid.media_path.as_posix(),
		})
	config = {'capsidsOnly': capsids_only, 'holdDuration': tour.hold_frames / tour.fps,
		'symmetryViews': views, 'capsidCards': capsid_cards}
	if not capsids_only:
		molecule_cards = []
		for molecule in molecule_catalog.MOLECULES:
			media_path = pathlib.Path(os.path.relpath(molecule.output_directory, capsids.OUT))
			molecule_cards.append({
				'code': molecule.code, 'title': molecule.title, 'group': molecule.group,
				'question': molecule.question, 'mediaPath': media_path.as_posix(),
			})
		config['moleculeCards'] = molecule_cards
	template = pathlib.Path(__file__).with_name('index.html').read_text(encoding='utf-8')
	name = 'capsids.html' if capsids_only else 'index.html'
	# Prevent text in the data from ending the inline script.
	payload = json.dumps(config).replace('<', r'\u003c')
	page = template.replace('__SHOWCASE_CONFIG__', payload)
	(directory / name).write_text(page, encoding='utf-8')


#============================================
def build(binary: pathlib.Path) -> None:
	"""Render individual capsids in order, then assemble the comparison movie."""
	for capsid in capsid_catalog.CAPSIDS:
		print(f'Rendering {capsid.name} capsid... ', end='', flush=True)
		capsids.build(binary, capsid)
		print('done', flush=True)
	print('Rendering synchronized capsid comparison... ', end='', flush=True)
	build_capsid_comparison.build()
	print('done', flush=True)
	publish_gallery(capsids.OUT, capsids_only=True)


#============================================
def main() -> None:
	"""Render the capsid gallery using the native Rust renderer."""
	binary = protein_animator.cli.renderer(__doc__)
	build(binary)


if __name__ == '__main__':
	main()
