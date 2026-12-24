"""Protect framing and endpoint direction for replication close-ups."""

import pytest

import builders.build_replication_closeups as closeups


#============================================
def test_fixed_crop_keeps_the_same_composition_across_native_viewports() -> None:
	"""Keep a role's union crop stable when native bounds shift with its viewport.

	A failure means a structural close-up can jump when its native renderer uses a
	different square viewport. Restore the viewport-origin correction in
	``placement`` so the same native composition stays in the proof area.
	"""
	first = closeups.placement((20, 40, 300, 200), 500)
	second = closeups.placement((120, 140, 300, 200), 700)

	assert first[2] == second[2]
	first_top_left = first[0] + first[2] * (20 - 250), first[1] + first[2] * (40 - 250)
	second_top_left = second[0] + second[2] * (120 - 350), second[1] + second[2] * (140 - 350)
	first_bottom_right = first[0] + first[2] * (320 - 250), first[1] + first[2] * (240 - 250)
	second_bottom_right = second[0] + second[2] * (420 - 350), second[1] + second[2] * (340 - 350)
	assert first_top_left == pytest.approx(second_top_left)
	assert first_bottom_right == pytest.approx(second_bottom_right)


#============================================
def test_reversed_closeups_hold_labeled_endpoints_in_native_reverse() -> None:
	"""Keep Pol I and Top1's displayed endpoint labels aligned with their motion.

	A failure means either lesson can begin or end at the opposite deposited pose.
	Restore the scene's reverse flag or its use in ``progress_at``.
	"""
	reversed_roles = [scene['role'] for scene in closeups.SCENES if scene['reverse']]

	assert reversed_roles == ['pol1_cycle', 'top1']
	for frame in (0, closeups.MOVING_START):
		display, native_progress = closeups.progress_at(frame, True)
		assert display == 0
		assert native_progress == 1
	for frame in (closeups.MOVING_END, closeups.FRAMES_PER_SCENE - 1):
		display, native_progress = closeups.progress_at(frame, True)
		assert display == 1
		assert native_progress == 0
