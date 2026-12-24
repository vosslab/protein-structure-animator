"""Timing and camera sampling for closed tours through ordered viewpoints."""

import bisect
import itertools
import dataclasses

import numpy
import scipy.spatial.transform


@dataclasses.dataclass(frozen=True)
class Tour:
	"""Hold each stop, then turn to the next one and close the loop.

	Each pair in stops gives a unique stop ID and the number of interior frames
	in its outgoing turn. Every stop uses the same hold duration in frames.
	"""

	stops: tuple[tuple[int, int], ...]
	hold_frames: int
	fps: int
	_boundaries: tuple[int, ...] = dataclasses.field(init=False, repr=False, compare=False)

	#============================================
	def __post_init__(self) -> None:
		if not self.stops or len({stop for stop, _ in self.stops}) != len(self.stops):
			raise ValueError('A tour requires distinct stop IDs')
		if self.hold_frames <= 0 or self.fps <= 0:
			raise ValueError('Hold duration and frame rate must be positive')
		if any(turn < 0 for _, turn in self.stops):
			raise ValueError('Turn frame counts must be nonnegative')
		leg_lengths = (self.hold_frames + turn for _, turn in self.stops)
		boundaries = tuple(itertools.accumulate(leg_lengths, initial=0))
		object.__setattr__(self, '_boundaries', boundaries)

	#============================================
	@property
	def frame_count(self) -> int:
		"""Return the total frames in one loop."""
		return self._boundaries[-1]

	#============================================
	@property
	def starts(self) -> dict[int, int]:
		"""Return the first held frame of each stop in playback order."""
		starts = {stop: start for (stop, _), start in
			zip(self.stops, self._boundaries[:-1], strict=True)}
		return starts

	#============================================
	def cue(self, index: int) -> tuple[int, bool]:
		"""Return the held or incoming stop ID and whether the camera is turning."""
		if not 0 <= index < self.frame_count:
			raise IndexError(f'Frame {index} is outside the tour')
		leg = bisect.bisect_right(self._boundaries, index) - 1
		turning = index >= self._boundaries[leg] + self.hold_frames
		stop_index = (leg + 1) % len(self.stops) if turning else leg
		stop, _ = self.stops[stop_index]
		return stop, turning

	#============================================
	def poses(self, orientations: dict[int, numpy.ndarray]) -> list[list[float]]:
		"""Sample proper world-to-camera matrices as native XYZ angles in degrees."""
		matrices = numpy.array([orientations[stop] for stop, _ in self.stops])
		if (matrices.shape != (len(self.stops), 3, 3)
			or not numpy.allclose(matrices @ matrices.transpose(0, 2, 1), numpy.eye(3))
			or not numpy.allclose(numpy.linalg.det(matrices), 1)):
			raise ValueError('Tour stops require proper rotation matrices')
		rotations = scipy.spatial.transform.Rotation.from_matrix(matrices)
		# Intrinsic XYZ equals the native order of fixed-axis Z, Y, X rotations.
		held_angles = rotations.as_euler('XYZ', degrees=True).tolist()
		frames = []
		for leg, (_, turn) in enumerate(self.stops):
			frames.extend(held_angles[leg].copy() for _ in range(self.hold_frames))
			if turn:
				destination = (leg + 1) % len(self.stops)
				endpoints = rotations[[leg, destination]]
				time = numpy.arange(1, turn + 1) / (turn + 1)
				eased = time * time * (3 - 2 * time)
				interpolate = scipy.spatial.transform.Slerp([0, 1], endpoints)
				interior = interpolate(eased).as_euler('XYZ', degrees=True)
				frames.extend(interior.tolist())
		return frames
