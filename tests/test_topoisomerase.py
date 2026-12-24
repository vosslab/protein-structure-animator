"""Semantic regression checks for type IIA and human Top1 teaching sequences."""

import math
import runpy

import pytest

import protein_animator.type_ii_gate as type_ii_gate


#============================================
def test_type_ib_free_end_rotates_without_a_connector_spur() -> None:
	"""Keep the detached teal 5-prime end at its swivel position."""
	builder = runpy.run_path('builders/build_replication_top1.py')
	time = 8.9
	blue, teal = builder['backbone_points'](time)
	free_index = next(index for index, point in enumerate(teal)
		if point[0] == builder['FREE_X'])
	free_end = teal[free_index]
	next_point = teal[free_index + 1]

	assert blue[free_index] == (builder['FREE_X'], builder['DNA_Y'] + builder['RADIUS'])
	assert free_end[1] == pytest.approx(builder['DNA_Y'] + 3 * builder['RADIUS'])
	assert free_end[1] == pytest.approx(builder['free_end_y'](time))
	assert next_point[1] > builder['DNA_Y'] + builder['RADIUS']

	assert builder['nick_is_open'](3) is False
	assert builder['swivel_amount'](3) == pytest.approx(0)
	assert builder['nick_is_open'](5) is True
	assert builder['swivel_amount'](5) == pytest.approx(0)
	assert builder['nick_is_open'](time) is True
	assert builder['swivel_amount'](time) == pytest.approx(.5)
	assert builder['nick_is_open'](12) is True
	assert builder['swivel_amount'](12) == pytest.approx(1)
	assert builder['nick_is_open'](15) is False
	assert builder['swivel_amount'](15) == pytest.approx(1)


#============================================
def test_type_ib_relaxation_ends_at_the_fixed_far_helix_coordinate() -> None:
	"""Keep both rails ending at the fixed right side as four turns become three."""
	builder = runpy.run_path('builders/build_replication_top1.py')
	blue_end = (builder['HELIX_END'], builder['DNA_Y'] + builder['RADIUS'])
	teal_end = (builder['HELIX_END'], builder['DNA_Y'] - builder['RADIUS'])

	for time, turns in ((5, 4), (15, 3)):
		blue, teal = builder['backbone_points'](time)
		phase_span = (builder['downstream_phase'](time, builder['HELIX_END'])
			- builder['downstream_phase'](time, builder['HELIX_START'])) / math.tau
		assert blue[-1] == pytest.approx(blue_end)
		assert teal[-1] == pytest.approx(teal_end)
		assert phase_span == pytest.approx(turns)


#============================================
def test_top1_cap_closes_before_nicking_and_stays_closed_through_resealing() -> None:
	"""Keep the authored cap closed while Top1 makes and reseals its one nick.

	A failure means the illustrated clasp can open during the catalytic sequence.
	Restore the close, reseal, then release order before rerunning this test.
	"""
	builder = runpy.run_path('builders/build_replication_top1.py')

	assert builder['cap_progress'](1.1) == pytest.approx(1)
	assert builder['cap_progress'](1.8) == pytest.approx(1)
	assert builder['cap_progress'](3.25) == pytest.approx(0)
	assert builder['cap_progress'](3.5) == pytest.approx(0)
	assert builder['cap_progress'](13.6) == pytest.approx(0)
	assert builder['cap_progress'](15) == pytest.approx(0)
	assert builder['cap_progress'](16.2) == pytest.approx(1)


#============================================
def test_type_iia_gate_cuts_before_centered_passage_then_reseals() -> None:
	"""Keep the two type IIA lessons' cut, passage, and reseal order readable.

	A failure means the shared classroom gate could teach passage before cleavage,
	lose the four-base stagger, or leave its broken fragments open after passage.
	Inspect the gate-state timing and repair the shared stage before rerunning.
	"""
	before_transport = type_ii_gate.state(2.1)
	centered_passage = type_ii_gate.state(4.3)
	passing = type_ii_gate.state(5.2)
	resealed = type_ii_gate.state(7.1)

	assert before_transport.cut_gap > 0 and before_transport.passage == 0
	assert (type_ii_gate.UPPER_CUT - type_ii_gate.LOWER_CUT) / type_ii_gate.PITCH == 4
	assert (centered_passage.left_offset, centered_passage.right_offset,
		centered_passage.cut_gap, centered_passage.passage) == pytest.approx(
		(-type_ii_gate.OPEN_DISTANCE, type_ii_gate.OPEN_DISTANCE,
			type_ii_gate.VISIBLE_CUT_GAP, .5)
	)
	assert (passing.left_offset, passing.right_offset, passing.cut_gap) == pytest.approx(
		(centered_passage.left_offset, centered_passage.right_offset, centered_passage.cut_gap)
	)
	assert (resealed.left_offset, resealed.right_offset, resealed.cut_gap,
		resealed.resealing) == (0, 0, 0, 1)


#============================================
def test_topo_iv_reuses_the_shared_passage_center_and_reseals() -> None:
	"""Keep Topo IV aligned with the shared type IIA gate's semantic pauses."""
	builder = runpy.run_path('builders/build_replication_termination.py')
	passage = type_ii_gate.state(builder['gate_elapsed'](9))
	resealed = type_ii_gate.state(builder['gate_elapsed'](10.8))

	assert passage.passage == type_ii_gate.state(4.3).passage == .5
	assert resealed.resealing == 1 and resealed.cut_gap == 0
