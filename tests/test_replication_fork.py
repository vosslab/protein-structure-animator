"""Protect the ordered fork-opening lesson from premature unwinding."""

import runpy


def test_helicase_arrives_before_unwinding_and_relief_follows_resealing() -> None:
	"""Keep DNA paired until contact, then release twist after the close-up."""
	builder = runpy.run_path('builders/build_replication_fork.py')
	fork_geometry = builder['fork_geometry']
	contact = builder['CONTACT']
	start = builder['START']
	pitch = builder['rep'].PITCH
	fps = builder['rep'].FPS
	fork_view_seconds = builder['FORK_VIEW_SECONDS']
	resume = builder['RESUME']
	end = builder['CHAPTER_SECONDS'] - builder['rep'].REPLAY_SECONDS

	# Check all 51 delivered 20 fps samples through the 2.5-second contact frame.
	for frame in range(round(contact * fps) + 1):
		fork, spacing = fork_geometry(frame / fps)
		assert fork == start
		assert spacing == pitch

	compression = [fork_geometry(frame / fps)
		for frame in range(round(contact * fps), round(fork_view_seconds * fps) + 1)]
	assert all(before[0] <= after[0] and before[1] >= after[1]
		for before, after in zip(compression, compression[1:]))
	overview = compression[-1]
	assert overview[0] > start
	assert overview[1] < pitch

	# The compressed overview remains intact until the close-up has resealed.
	assert all(fork_geometry(frame / fps) == overview
		for frame in range(round(fork_view_seconds * fps), round(resume * fps) + 1))

	relief = [fork_geometry(frame / fps)
		for frame in range(round(resume * fps), round(end * fps) + 1)]
	assert all(before[0] <= after[0] and before[1] <= after[1]
		for before, after in zip(relief, relief[1:]))
	assert relief[-1][1] == pitch
