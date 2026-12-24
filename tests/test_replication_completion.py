"""Protect the completion record consumed by the replication film builder."""

import pathlib

import pytest

import protein_animator.replication as replication
import protein_animator.svg as svg


#============================================
def test_interrupted_chapter_removes_its_previous_completion_record(
	tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""Keep an interrupted rerender from presenting mixed frames as complete.

	If this fails, withdraw the previous completion record before the builder
	replaces any frame so the combined film rejects the mixed sequence.
	"""
	binary = tmp_path / 'renderer'
	binary.write_text('renderer identity')
	output = tmp_path / 'chapter'
	frames = output / 'frames'
	frames.mkdir(parents=True)
	for index in range(replication.FPS):
		(frames / f'frame_{index:03d}.png').write_text('old frame')
	record = output / 'render.json'
	record.write_text(f'{{"frames": {replication.FPS}, "fps": {replication.FPS}}}')

	def interrupt_render(scene: str, path: pathlib.Path) -> None:
		if path.name == 'frame_001.png':
			raise RuntimeError('interrupted')
		path.write_text('new frame')

	monkeypatch.setattr(svg, 'render', interrupt_render)
	chapter = replication.Chapter(scene=lambda t, protein: '', seconds=1,
		title='Test chapter', description='Test scene', stills=((0, 'still.svg'),),
		poster='still.svg')
	with pytest.raises(RuntimeError, match='interrupted'):
		chapter.build(binary, output)

	assert (frames / 'frame_000.png').read_text() == 'new frame'
	assert (frames / 'frame_001.png').read_text() == 'old frame'
	assert not record.exists()
