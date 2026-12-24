"""Protect the checked-in preview from ATP's supported render checkpoints."""

import json
import runpy
import pathlib

import pytest


#============================================
def test_atp_previews_require_a_complete_run_even_when_all_filenames_exist(
	tmp_path: pathlib.Path) -> None:
	"""Require the latest completion record before consuming old and new PNGs together."""
	alpha_sources = runpy.run_path('devel/capture_readme_visuals.py')['alpha_sources']
	source = tmp_path / 'atp_synthase_motor'
	frames = source / 'frames'
	frames.mkdir(parents=True)
	paths = [frames / f'frame_{index:03d}.png' for index in range(125)]
	for path in paths:
		path.touch()
	(source / 'preparation.json').write_text('{"frames": 125, "fps": 25, "seconds": 5}')
	receipt = source / 'render.json'
	receipt.write_text('{"rendered_indices": [0, 62, 124]}')
	with pytest.raises(ValueError, match='cover all 125'):
		alpha_sources(source)

	receipt.write_text(json.dumps({'rendered_indices': list(reversed(range(125)))}))
	assert alpha_sources(source) == paths
