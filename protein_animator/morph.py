"""Interpolate registered protein endpoints with measured distance and contact pilots."""

import dataclasses

import numpy
import scipy.spatial
import scipy.spatial.transform


@dataclasses.dataclass(frozen=True)
class Path:
	"""A registered endpoint path with groupwise rotations and relaxed guide frames."""

	start: numpy.ndarray
	end: numpy.ndarray
	keys: tuple[tuple[str, int, str, str], ...]
	splits: tuple[tuple[str, int], ...] = ()
	_groups: tuple[tuple[numpy.ndarray, numpy.ndarray | None], ...] = dataclasses.field(
		init=False, repr=False)
	_adjacent: numpy.ndarray = dataclasses.field(init=False, repr=False)
	_adjacent_set: frozenset[tuple[int, int]] = dataclasses.field(init=False, repr=False)
	_guides: dict[float, numpy.ndarray] = dataclasses.field(init=False, repr=False)

	#============================================
	def __post_init__(self) -> None:
		"""Validate endpoints and prepare transforms, distance constraints, and guides."""
		start = numpy.asarray(self.start, dtype=float)
		end = numpy.asarray(self.end, dtype=float)
		if start.shape != end.shape or start.ndim != 2 or start.shape[1] != 3:
			raise ValueError('Endpoints must have the same N by 3 shape')
		if len(self.keys) != len(start):
			raise ValueError('Endpoint coordinate count must match residue keys')
		if not numpy.isfinite(start).all() or not numpy.isfinite(end).all():
			raise ValueError('Endpoints must contain only finite coordinates')
		if len(set(self.keys)) != len(self.keys):
			raise ValueError('Residue keys must be unique')
		object.__setattr__(self, 'start', start.copy())
		object.__setattr__(self, 'end', end.copy())
		groups = _groups(self.keys, self.splits)
		prepared_groups = tuple((indices, proper_rotation(start[indices], end[indices]))
			for indices in groups)
		object.__setattr__(self, '_groups', prepared_groups)
		adjacent = _adjacent_pairs(self.keys)
		object.__setattr__(self, '_adjacent', adjacent)
		adjacent_set = frozenset(tuple(sorted(pair)) for pair in adjacent.tolist())
		object.__setattr__(self, '_adjacent_set', adjacent_set)
		guides = {0.0: start.copy(), 1.0: end.copy()}
		for level in range(3):
			positions = sorted(guides)
			for left, right in zip(positions, positions[1:]):
				middle = (left + right) / 2
				seed = self._seed(middle)
				left_shift = guides[left] - self._seed(left)
				right_shift = guides[right] - self._seed(right)
				initial = seed + (left_shift + right_shift) / 2
				guides[middle] = self._relax(initial, middle)
		object.__setattr__(self, '_guides', guides)

	#============================================
	def coordinates(self, progress: float) -> numpy.ndarray:
		"""Return interpolated coordinates at progress in the closed zero-one interval."""
		if not 0 <= progress <= 1:
			raise ValueError('Progress must be between zero and one')
		if progress == 0:
			return self.start.copy()
		if progress == 1:
			return self.end.copy()
		positions = sorted(self._guides)
		left = max(position for position in positions if position <= progress)
		right = min(position for position in positions if position >= progress)
		if left == right:
			return self._guides[left].copy()
		fraction = (progress - left) / (right - left)
		seed = self._seed(progress)
		left_shift = self._guides[left] - self._seed(left)
		right_shift = self._guides[right] - self._seed(right)
		initial = seed + (1 - fraction) * left_shift + fraction * right_shift
		coordinates = self._relax(initial, progress)
		return coordinates

	#============================================
	def _seed(self, progress: float) -> numpy.ndarray:
		"""Build the groupwise shortest-arc endpoint interpolation seed."""
		coordinates = numpy.empty_like(self.start)
		for indices, rotation in self._groups:
			start = self.start[indices]
			end = self.end[indices]
			if rotation is None:
				coordinates[indices] = (1 - progress) * start + progress * end
				continue
			start_center = start.mean(axis=0)
			end_center = end.mean(axis=0)
			partial_rotation = scipy.spatial.transform.Rotation.from_rotvec(
				progress * scipy.spatial.transform.Rotation.from_matrix(rotation).as_rotvec()
			).as_matrix()
			local = ((1 - progress) * (start - start_center)
				+ progress * (end - end_center) @ rotation.T)
			coordinates[indices] = local @ partial_rotation + (
				(1 - progress) * start_center + progress * end_center)
		return coordinates

	#============================================
	def _relax(self, coordinates: numpy.ndarray, progress: float) -> numpy.ndarray:
		"""Relax adjacent distances and new short contacts from a seeded coordinate frame."""
		work = coordinates.copy()
		if len(work) < 2:
			return work
		if len(self._adjacent):
			start_distance = _pair_distances(self.start, self._adjacent)
			end_distance = _pair_distances(self.end, self._adjacent)
			target = (1 - progress) * start_distance + progress * end_distance
		for iteration in range(80):
			if iteration % 10 == 0:
				contacts = scipy.spatial.cKDTree(work).query_pairs(
					3.8, output_type='ndarray')
				contacts = _nonadjacent(contacts, self._adjacent_set)
				if len(contacts):
					start_contact = _pair_distances(self.start, contacts)
					end_contact = _pair_distances(self.end, contacts)
					minimum = numpy.minimum(3.5, numpy.minimum(start_contact, end_contact))
				else:
					minimum = numpy.empty(0)
			if len(contacts):
				_correct_distances(work, contacts, minimum, .4, repulsive=True)
			if len(self._adjacent):
				_correct_distances(work, self._adjacent, target, .48, repulsive=False)
		return work


#============================================
def _groups(keys: tuple[tuple[str, int, str, str], ...],
	splits: tuple[tuple[str, int], ...]) -> tuple[numpy.ndarray, ...]:
	"""Return one index group per chain and requested residue side of each split."""
	thresholds: dict[str, list[int]] = {}
	for chains, sequence in splits:
		for chain in chains:
			thresholds.setdefault(chain, []).append(sequence)
	groups: list[numpy.ndarray] = []
	for chain in sorted({key[0] for key in keys}):
		chain_indices = [index for index, key in enumerate(keys) if key[0] == chain]
		chain_thresholds = sorted(thresholds.get(chain, []))
		for lower, upper in zip([-numpy.inf] + chain_thresholds,
			chain_thresholds + [numpy.inf]):
			indices = [index for index in chain_indices if lower <= keys[index][1] < upper]
			if indices:
				groups.append(numpy.array(indices, dtype=int))
	result = tuple(groups)
	return result


#============================================
def proper_rotation(source: numpy.ndarray, target: numpy.ndarray) -> numpy.ndarray | None:
	"""Return the proper row-vector Kabsch rotation or None for an unoriented group."""
	if len(source) < 3:
		return None
	source_centered = source - source.mean(axis=0)
	target_centered = target - target.mean(axis=0)
	if numpy.linalg.matrix_rank(source_centered) < 2 or numpy.linalg.matrix_rank(target_centered) < 2:
		return None
	left, _, right = numpy.linalg.svd(source_centered.T @ target_centered)
	proper = numpy.diag([1, 1, numpy.linalg.det(left @ right)])
	rotation = left @ proper @ right
	return rotation


#============================================
def _adjacent_pairs(keys: tuple[tuple[str, int, str, str], ...]) -> numpy.ndarray:
	"""Return author-adjacent pairs in sorted insertion-aware residue order."""
	by_chain: dict[str, list[tuple[int, str, int]]] = {}
	positions: set[tuple[str, int, str]] = set()
	for index, key in enumerate(keys):
		chain, sequence, insertion, _ = key
		position = (chain, sequence, insertion)
		if position in positions:
			raise ValueError('Residue author positions must be unique')
		positions.add(position)
		by_chain.setdefault(chain, []).append((sequence, insertion, index))
	pairs: list[tuple[int, int]] = []
	for residues in by_chain.values():
		ordered = sorted(residues)
		for first, second in zip(ordered, ordered[1:]):
			if first[0] == second[0] or second[0] == first[0] + 1:
				pairs.append((first[2], second[2]))
	result = numpy.array(pairs, dtype=int)
	if result.size == 0:
		result = numpy.empty((0, 2), dtype=int)
	return result


#============================================
def _pair_distances(coordinates: numpy.ndarray, pairs: numpy.ndarray) -> numpy.ndarray:
	"""Return Euclidean distances for indexed coordinate pairs."""
	vector = coordinates[pairs[:, 0]] - coordinates[pairs[:, 1]]
	distances = numpy.linalg.norm(vector, axis=1)
	return distances


#============================================
def _nonadjacent(pairs: numpy.ndarray, adjacent: frozenset[tuple[int, int]]) -> numpy.ndarray:
	"""Remove consecutive-residue pairs from a spatial contact list."""
	if len(pairs) == 0 or not adjacent:
		return pairs
	keep = [tuple(pair) not in adjacent for pair in pairs.tolist()]
	result = pairs[numpy.array(keep, dtype=bool)]
	return result


#============================================
def _correct_distances(coordinates: numpy.ndarray, pairs: numpy.ndarray,
	target: numpy.ndarray, factor: float, repulsive: bool) -> None:
	"""Move pairs toward target distances with signed or repulsive correction."""
	vector = coordinates[pairs[:, 0]] - coordinates[pairs[:, 1]]
	distance = numpy.linalg.norm(vector, axis=1)
	if numpy.any((distance == 0) & (target != 0)):
		raise ValueError('Coincident sites cannot satisfy a nonzero distance constraint')
	nonzero = distance > 0
	if not numpy.any(nonzero):
		return
	selected_pairs = pairs[nonzero]
	selected_vector = vector[nonzero]
	selected_distance = distance[nonzero]
	selected_target = target[nonzero]
	adjustment = selected_target / selected_distance - 1
	if repulsive:
		adjustment = numpy.maximum(0, adjustment)
	shift = selected_vector * (factor * adjustment)[:, None]
	numpy.add.at(coordinates, selected_pairs[:, 0], shift)
	numpy.add.at(coordinates, selected_pairs[:, 1], -shift)
