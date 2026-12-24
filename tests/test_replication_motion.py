"""Protect the causal order of the replication motion lessons."""

import builders.build_replication_lagging as lagging
import builders.build_replication_leading as leading
import builders.build_replication_maturation as maturation
import builders.build_replication_origin as origin
import builders.build_replication_priming as priming
import builders.build_replication_termination as termination
import pytest
import protein_animator.gyrase as gyrase
import protein_animator.replication as rep
import protein_animator.type_ii_gate as type_ii_gate


#============================================
def sampled_calls(scene: rep.Frame, time: float) -> list[tuple[str, float, float | None]]:
	"""Run one scene with the public protein-resolver calling convention."""
	calls: list[tuple[str, float, float | None]] = []

	def protein(name: str, tilt: float = 1, *, progress: float | None = None) -> str:
		calls.append((name, tilt, progress))
		return ''

	scene(time, protein)
	return calls


#============================================
def motion_progress(calls: list[tuple[str, float, float | None]], name: str) -> float:
	"""Return the one explicit motion coordinate commanded for a native protein."""
	matches = [progress for called_name, _, progress in calls if called_name == name]
	assert len(matches) == 1
	assert matches[0] is not None
	return matches[0]


#============================================
def topo_iv_time(elapsed: float) -> float:
	"""Return the public Topo IV time for one local gate state."""
	if elapsed <= 4.3:
		time = elapsed + 4.7
	else:
		time = 9 + (elapsed - 4.3) * 1.8 / 2.3
	return time


#============================================
def lagging_calls(time: float, cycle: lagging.Cycle) -> list[tuple[str, float, float | None]]:
	"""Sample one lagging-strand cycle without resolving structural inputs."""
	def scene(sample: float, protein: rep.Protein) -> str:
		art = lagging.fragment(sample, protein, cycle)
		return art

	calls = sampled_calls(scene, time)
	return calls


#============================================
def test_type_iia_native_gates_follow_the_cut_and_shared_gate_state() -> None:
	"""Keep both type IIA protein hinges synchronized with cut DNA and resealing.

	A failure means a deposited protein can open before the explanatory DNA gate is
	cut, or that its motion has drifted from the shared passage and resealing state.
	Repair the caller so it passes ``GateState.gate_open`` to the native pose.
	"""
	# Each pair maps a local gate state to the public gyrase and Topo IV scenes.
	# The selected states establish the biological order without constraining captions
	# or the surrounding camera choreography.
	for elapsed in (1.2, 1.6, 3.3, 4.3, 6.6):
		values = type_ii_gate.state(elapsed)
		gyrase_progress = motion_progress(
			sampled_calls(gyrase.closeup, elapsed), 'gyrase_gate')
		topo_iv_progress = motion_progress(
			sampled_calls(termination.scene, topo_iv_time(elapsed)), 'topo4_gate')

		assert gyrase_progress == values.gate_open
		assert topo_iv_progress == values.gate_open

	cut = type_ii_gate.state(1.6)
	opened = type_ii_gate.state(3.3)
	passed = type_ii_gate.state(4.3)
	resealed = type_ii_gate.state(6.6)
	assert cut.cleavage == 1 and cut.gate_open == 0
	assert opened.cleavage == 1 and opened.cut_gap > 0 and opened.gate_open > 0
	assert passed.gate_open > 0
	assert resealed.gate_open == resealed.cut_gap == 0


#============================================
def test_dnab_and_clamp_close_only_after_their_strands_enter() -> None:
	"""Keep both loading gates open until their authored strand entry completes.

	A failure means a ring can close around an unthreaded strand. Restore the
	entry-before-closure ordering in the relevant loading scene.
	"""
	dnab_before_close = motion_progress(sampled_calls(origin.loading, 7.9), 'helicase_load')
	dnab_closed = motion_progress(sampled_calls(origin.loading, 10.0), 'helicase_load')
	clamp_before_close = motion_progress(
		sampled_calls(leading.loading_closeup, 3.2), 'clamp_load')
	clamp_closed = motion_progress(sampled_calls(leading.loading_closeup, 5.0), 'clamp_load')

	assert dnab_before_close == clamp_before_close == 0
	assert dnab_closed == clamp_closed == 1


#============================================
def test_pol_iii_stays_bound_for_each_extension_then_releases() -> None:
	"""Keep the two Okazaki extensions continuous before their release motions.

	A failure means a growing fragment lacks its bound Pol III pose or a completed
	cycle retains it. Restore the cycle's bound interval or release boundary.
	"""
	for cycle in (lagging.FIRST, lagging.SECOND):
		for time in (cycle.engage_finish, (cycle.engage_finish + cycle.dna_finish) / 2,
				cycle.dna_finish):
			progress = motion_progress(lagging_calls(time, cycle), 'pol3_cycle')
			assert progress == 1

		after_release = lagging_calls(cycle.exit_finish, cycle)
		assert not [name for name, _, _ in after_release if name == 'pol3_cycle']


#============================================
def test_ssb_and_pol_i_finish_each_template_handoff_before_the_next_enzyme() -> None:
	"""Keep the lagging-template handoffs in their causal molecular order.

	A failure means SSB can leave before protecting the template, primase can
	arrive before that release, or Pol I can hand its replacement to ligase from
	an incorrect registered state. Restore the builder's bound-state order.
	"""
	ssb_open = motion_progress(sampled_calls(priming.scene, .9), 'ssb')
	ssb_captured = motion_progress(sampled_calls(priming.scene, 2.7), 'ssb')
	ssb_handoff_calls = sampled_calls(priming.scene, 4.5)
	ssb_released_calls = sampled_calls(priming.scene, 4.8)
	primase_calls = sampled_calls(priming.scene, 5.0)

	assert ssb_open == 0
	assert ssb_captured == 1
	assert [name for name, _, _ in ssb_handoff_calls if name == 'ssb']
	assert not [name for name, _, _ in ssb_handoff_calls if name == 'primase']
	assert not [name for name, _, _ in ssb_released_calls if name == 'ssb']
	assert [name for name, _, _ in primase_calls if name == 'primase']

	pol_i_open = motion_progress(sampled_calls(maturation.scene, 2.55), 'pol1_cycle')
	pol_i_closed = motion_progress(sampled_calls(maturation.scene, 4.5), 'pol1_cycle')
	pol_i_reopened = motion_progress(sampled_calls(maturation.scene, 7.15), 'pol1_cycle')
	pol_i_handoff_calls = sampled_calls(maturation.scene, 7.15)
	ligase_calls = sampled_calls(maturation.scene, 8.5)

	assert pol_i_open == 1
	assert pol_i_closed == 0
	assert pol_i_reopened == 1
	assert [name for name, _, _ in pol_i_handoff_calls if name == 'pol1_cycle']
	assert not [name for name, _, _ in pol_i_handoff_calls if name == 'ligase']
	assert not [name for name, _, _ in ligase_calls if name.startswith('pol1')]
	assert [name for name, _, _ in ligase_calls if name == 'ligase']


#============================================
def test_okazaki_rna_primers_remain_after_polymerase_arrival(
	monkeypatch: pytest.MonkeyPatch) -> None:
	"""Keep completed RNA primers in both fragments through the handoff.

	A failure means the lagging-strand view loses primer molecules after Pol III
	arrives. Restore the primer's molecular lifetime independently of the short
	contact cue and terminal label.
	"""
	strands: list[tuple[float, float, tuple[str, str, str]]] = []

	def strand_spy(x1: float, x2: float, y: float,
		palette: tuple[str, str, str], toward: int, *, pitch: float = 24,
		phase: float = 0) -> str:
		strands.append((x1, x2, palette))
		return ''

	monkeypatch.setattr(lagging.syn, 'strand', strand_spy)
	for cycle in (lagging.FIRST, lagging.SECOND):
		lagging.fragment(cycle.arrival_start, lambda name, tilt=1, **kwargs: '', cycle)
		lagging.fragment(cycle.exit_finish, lambda name, tilt=1, **kwargs: '', cycle)

		rna_fragments = [call for call in strands if call[2] == lagging.syn.RNA]
		assert len(rna_fragments) == 2
		assert all(x2 == cycle.primer_right for _, x2, _ in rna_fragments)
		strands.clear()
