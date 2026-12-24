"""Protect the ordered fork-opening lesson from premature unwinding."""

import runpy


def test_helicase_arrives_before_unwinding_and_gyrase_relaxes_twist() -> None:
	"""Keep DNA paired until contact, then retain advancing fork relief."""
	builder = runpy.run_path('builders/build_replication_fork.py')
	geometry = builder['fork_geometry']
	contact = builder['CONTACT']
	bound = builder['BOUND']
	start = builder['START']
	pitch = builder['rep'].PITCH

	# Check every delivered 20 fps sample before contact, rather than only key times.
	for frame in range(round(contact * builder['rep'].FPS) + 1):
		moment = frame / builder['rep'].FPS
		fork, spacing = geometry(moment)
		assert fork == start
		assert spacing == pitch

	docked_fork, docked_spacing = geometry(bound)
	# Relief becomes visually apparent shortly after gyrase docks.
	later_fork, later_spacing = geometry(bound + 3)
	assert docked_fork > start
	assert docked_spacing < pitch
	assert later_fork > docked_fork
	assert docked_spacing < later_spacing <= pitch
