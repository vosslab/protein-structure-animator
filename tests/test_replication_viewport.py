"""Protect fixed native replication viewport framing."""

import pathlib

import pytest
import protein_animator.replication as replication
import protein_animator.replication_proteins as proteins
import protein_animator.svg as svg


#============================================
def test_top1_uses_measured_larger_square_without_changing_other_poses(
	monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
	"""Keep the Top1 hinge motion inside a fixed, centered larger native square."""
	scenes: list[dict] = []

	def render_spy(*args: object, **kwargs: object) -> str:
		scenes.append(args[4])
		assert kwargs['check_viewbox'] is True
		return ''

	monkeypatch.setattr(replication.svg, 'protein', render_spy)
	for pose_name in ('top1', 'ligase'):
		pose = proteins.POSES[pose_name]
		replication.enzyme(tmp_path / 'pose.json', tmp_path / 'oxide', tmp_path / 'source', 1, pose)

	assert scenes[0]['width'] == scenes[0]['height'] == 640
	assert scenes[1]['width'] == scenes[1]['height'] == 520


#============================================
def test_replication_viewport_rejects_a_trimmed_native_edge(
	monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
	"""Make a tight native crop fail before it can cut off a protein in a lesson."""
	settings = tmp_path / 'top1.json'
	scene = {'width': 520, 'height': 520, 'orientation': [0, 0, 0],
		'framing': {'scale': 1}}

	def native_run(command: list[pathlib.Path | str], check: bool) -> None:
		path = pathlib.Path(command[-1])
		path.write_text('<svg viewBox="100 118 368 402"><defs></defs><g/></svg>')

	monkeypatch.setattr(svg.subprocess, 'run', native_run)
	with pytest.raises(ValueError, match='reaches the replication scene edge'):
		svg.protein(tmp_path / 'oxide', tmp_path / 'source', settings, [0, 0, 0], scene,
			check_viewbox=True)


#============================================
def test_replication_viewport_accepts_a_native_margin(
	monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
	"""Keep Top1's known native crop inside its enlarged projection square."""
	settings = tmp_path / 'top1.json'
	scene = {'width': 640, 'height': 640, 'orientation': [0, 0, 0],
		'framing': {'scale': 1}}

	def native_run(command: list[pathlib.Path | str], check: bool) -> None:
		path = pathlib.Path(command[-1])
		path.write_text('<svg viewBox="100 118 368 402"><defs></defs><g/></svg>')

	monkeypatch.setattr(svg.subprocess, 'run', native_run)
	art = svg.protein(tmp_path / 'oxide', tmp_path / 'source', settings, [0, 0, 0], scene,
		check_viewbox=True)

	assert 'translate(-320.0 -320.0)' in art
