"""Prepare registered endpoint and authored hinge motions from CA coordinate sites."""

import dataclasses
import pathlib

import numpy
import scipy.spatial.transform

import protein_animator.morph as morph
import protein_animator.motion_sites as motion_sites


@dataclasses.dataclass(frozen=True)
class Pair:
	"""Experimental endpoint pair and the author-residue ranges used to register it."""

	start: str
	anchors: tuple[tuple[str, int, int], ...]
	splits: tuple[tuple[str, int], ...] = ()


@dataclasses.dataclass(frozen=True)
class Hinge:
	"""An authored rotation of selected sites and their remaining deposited sites."""

	selected_chains: str
	pivot: tuple[float, float, float]
	axis: tuple[float, float, float]
	selected_degrees: float
	remaining_degrees: float
	residue_range: tuple[int, int] | None = None


@dataclasses.dataclass
class Prepared:
	"""A selected CA model and a motion that can be written for one progress value."""

	sites: motion_sites.Sites
	record: dict
	path: morph.Path | None = None
	hinge: Hinge | None = None

	def coordinates(self, progress: float) -> numpy.ndarray:
		"""Return coordinates for progress from zero through one, inclusive."""
		_progress(progress)
		if self.path is not None:
			coordinates = self.path.coordinates(progress)
			return coordinates
		if self.hinge is None:
			raise ValueError('Prepared motion has neither endpoint path nor hinge')
		coordinates = self.sites.xyz.copy()
		if progress == 0:
			return coordinates
		axis = _hinge_axis(self.hinge.axis)
		pivot = numpy.array(self.hinge.pivot, dtype=float)
		selected = _hinge_selection(self.sites.keys, self.hinge)
		remaining = ~selected
		selected_angle = self.hinge.selected_degrees * progress
		remaining_angle = self.hinge.remaining_degrees * progress
		if selected_angle != 0:
			coordinates[selected] = _hinge_transform(
				coordinates[selected], pivot, axis, selected_angle)
		if remaining_angle != 0:
			coordinates[remaining] = _hinge_transform(
				coordinates[remaining], pivot, axis, remaining_angle)
		return coordinates

	def write(self, path: pathlib.Path, progress: float) -> None:
		"""Write a generated CA-only mmCIF frame with motion_sites readback validation."""
		self.sites.write(path, self.coordinates(progress))


def prepare(reference: pathlib.Path, chains: tuple[str, ...], motion: Pair | Hinge,
	start: pathlib.Path | None) -> Prepared:
	"""Select requested chains and construct the requested coordinate motion."""
	reference_sites = motion_sites.read(reference, chains)
	if isinstance(motion, Pair):
		if start is None:
			raise ValueError('Pair motion requires a start structure')
		return _prepare_pair(reference, reference_sites, motion, start, chains)
	if start is not None:
		raise ValueError('Hinge motion uses its reference structure and requires no start structure')
	return _prepare_hinge(reference, reference_sites, motion, chains)


def _prepare_pair(reference: pathlib.Path, reference_sites: motion_sites.Sites, motion: Pair,
	start: pathlib.Path, chains: tuple[str, ...]) -> Prepared:
	"""Register a selected start endpoint onto the reference before interpolation."""
	start_sites = motion_sites.read(start, chains)
	reference_keys, start_keys = reference_sites.matched_keys(start_sites)
	if not reference_keys:
		raise ValueError('The requested structures have no matched CA sites')
	matched_chains = {key[0] for key in reference_keys}
	missing_matches = tuple(chain for chain in chains if chain not in matched_chains)
	if missing_matches:
		raise ValueError(f'Requested motion chains have no matched CA sites {missing_matches}')
	reference_matched = reference_sites.subset(reference_keys)
	start_matched = start_sites.subset(start_keys)
	anchor_indices = numpy.array([
		index for index, key in enumerate(reference_keys) if _is_anchor(key, motion.anchors)])
	if len(anchor_indices) < 3:
		raise ValueError('Anchor ranges select fewer than three matched CA sites')
	reference_anchors = reference_matched.xyz[anchor_indices]
	start_anchors = start_matched.xyz[anchor_indices]
	rotation, translation = _kabsch(start_anchors, reference_anchors)
	registered_start = start_matched.xyz @ rotation + translation
	residuals = start_anchors @ rotation + translation - reference_anchors
	rmsd = float(numpy.sqrt(numpy.mean(numpy.sum(residuals ** 2, axis=1))))
	path = morph.Path(registered_start, reference_matched.xyz, reference_keys, motion.splits)
	reference_key_set = set(reference_keys)
	start_key_set = set(start_keys)
	reference_only = tuple(key for key in reference_sites.keys if key not in reference_key_set)
	start_only = tuple(key for key in start_sites.keys if key not in start_key_set)
	record = {
		'class': 'experimental_endpoint_interpolation',
		'method': 'proper Kabsch registration, domain rotation and constrained C-alpha interpolation',
		'reference': reference.name,
		'start': {'code': motion.start, 'filename': start.name},
		'identity_convention': (
			'aligned polymer positions in reference order by author chain, label sequence '
			'ID, and component ID; retained keys preserve deposited author residue numbering '
			'and insertion codes'),
		'selected_counts': {
			'reference': len(reference_sites.keys),
			'start': len(start_sites.keys),
		},
		'matched_count': len(reference_keys),
		'omissions': {
			'reference_only': _key_records(reference_only),
			'start_only': _key_records(start_only),
		},
		'anchor_ranges': [_range_record(anchor) for anchor in motion.anchors],
		'anchor_matched_count': len(anchor_indices),
		'rotation_group_splits': [_split_record(split) for split in motion.splits],
		'rotation': rotation.tolist(),
		'translation': translation.tolist(),
		'determinant': float(numpy.linalg.det(rotation)),
		'registration_rmsd': rmsd,
		'illustrative_purpose': (
			'registered interpolation between experimentally determined endpoint '
			'conformations; intermediate coordinates and timing are illustrative, '
			'not a measured molecular trajectory or kinetics'),
	}
	prepared = Prepared(reference_matched, record, path=path)
	return prepared


def _prepare_hinge(reference: pathlib.Path, sites: motion_sites.Sites, motion: Hinge,
	chains: tuple[str, ...]) -> Prepared:
	"""Prepare the deterministic authored rigid-body hinge transform."""
	axis = _hinge_axis(motion.axis)
	if not set(motion.selected_chains).issubset(set(chains)):
		raise ValueError('Hinge selected chains must be included in the requested chains')
	if motion.residue_range is not None and motion.residue_range[0] > motion.residue_range[1]:
		raise ValueError('Hinge residue range must be ordered inclusively')
	selected = _hinge_selection(sites.keys, motion)
	remaining = ~selected
	if not numpy.any(selected) or not numpy.any(remaining):
		raise ValueError('Hinge selected and remaining sites must both be nonempty')
	selected_rotation = _hinge_rotation(axis, motion.selected_degrees)
	remaining_rotation = _hinge_rotation(axis, motion.remaining_degrees)
	pivot = numpy.array(motion.pivot, dtype=float)
	record = {
		'class': 'authored_rigid_hinge',
		'method': 'independent signed rigid rotations about one fixed axis and pivot',
		'reference': reference.name,
		'start': None,
		'identity_convention': 'deposited CA sites retain their author identities',
		'selected_counts': {'reference': len(sites.keys), 'start': None},
		'matched_count': len(sites.keys),
		'omissions': {'reference_only': [], 'start_only': []},
		'anchor_ranges': [],
		'rotation_group_splits': [],
		'registration_rmsd': None,
		'hinge': {
			'selected_chains': motion.selected_chains,
			'residue_range': list(motion.residue_range) if motion.residue_range is not None else None,
			'pivot': pivot.tolist(),
			'axis': axis.tolist(),
			'selected_degrees': float(motion.selected_degrees),
			'remaining_degrees': float(motion.remaining_degrees),
		},
		'actual_rotation': {
			'selected': selected_rotation.tolist(),
			'remaining': remaining_rotation.tolist(),
		},
		'translation': {
			'selected': (pivot - selected_rotation @ pivot).tolist(),
			'remaining': (pivot - remaining_rotation @ pivot).tolist(),
		},
		'determinant': {
			'selected': float(numpy.linalg.det(selected_rotation)),
			'remaining': float(numpy.linalg.det(remaining_rotation)),
		},
		'illustrative_purpose': (
			'authored rigid hinge motion for teaching, not a measured trajectory or kinetics'),
	}
	prepared = Prepared(sites, record, hinge=motion)
	return prepared


def _kabsch(source: numpy.ndarray, target: numpy.ndarray) -> tuple[numpy.ndarray, numpy.ndarray]:
	"""Return the proper row-vector transform that minimizes source-to-target distance."""
	source_center = source.mean(axis=0)
	target_center = target.mean(axis=0)
	rotation = morph.proper_rotation(source, target)
	if rotation is None:
		raise ValueError('Anchor coordinates cannot define a proper rotation')
	translation = target_center - source_center @ rotation
	return rotation, translation


#============================================
def _hinge_axis(axis_values: tuple[float, float, float]) -> numpy.ndarray:
	"""Return a finite unit axis for an authored hinge rotation."""
	axis = numpy.array(axis_values, dtype=float)
	norm = numpy.linalg.norm(axis)
	if not numpy.isfinite(axis).all() or not numpy.isfinite(norm) or norm == 0:
		raise ValueError('Hinge axis must be finite and nonzero')
	result = axis / norm
	return result


#============================================
def _hinge_selection(keys: tuple[tuple[str, int, str, str], ...], hinge: Hinge) -> numpy.ndarray:
	"""Return the author-chain and optional inclusive-range selection for one hinge half."""
	if hinge.residue_range is None:
		result = numpy.array([key[0] in hinge.selected_chains for key in keys])
		return result
	first, last = hinge.residue_range
	result = numpy.array([
		key[0] in hinge.selected_chains and first <= key[1] <= last for key in keys])
	return result


#============================================
def _hinge_rotation(axis: numpy.ndarray, degrees: float) -> numpy.ndarray:
	"""Return the row-vector rotation matrix for one signed authored hinge angle."""
	result = scipy.spatial.transform.Rotation.from_rotvec(
		numpy.radians(degrees) * axis).as_matrix()
	return result


#============================================
def _hinge_transform(coordinates: numpy.ndarray, pivot: numpy.ndarray, axis: numpy.ndarray,
	degrees: float) -> numpy.ndarray:
	"""Return sites rotated about one pivot by one signed authored hinge angle."""
	rotation = _hinge_rotation(axis, degrees)
	result = (coordinates - pivot) @ rotation.T + pivot
	return result


def _is_anchor(key: tuple[str, int, str, str], anchors: tuple[tuple[str, int, int], ...]) -> bool:
	"""Return whether a CA identity belongs to any inclusive author-range anchor."""
	chain, sequence, _, _ = key
	selected = any(chain in group and first <= sequence <= last
		for group, first, last in anchors)
	return selected


def _key_records(keys: tuple) -> list[dict]:
	"""Convert residue identities to JSON-safe records."""
	records = [
		{'auth_chain': chain, 'auth_seq_id': sequence, 'ins': insertion, 'comp': component}
		for chain, sequence, insertion, component in keys
	]
	return records


def _range_record(anchor: tuple[str, int, int]) -> dict:
	"""Convert an anchor range to a JSON-safe record."""
	chains, first, last = anchor
	record = {'auth_chain_group': chains, 'first': first, 'last': last}
	return record


def _split_record(split: tuple[str, int]) -> dict:
	"""Convert one chain-group residue split to JSON-safe metadata."""
	chains, residue = split
	record = {'auth_chain_group': chains, 'auth_seq_id': residue}
	return record


def _progress(progress: float) -> None:
	"""Reject coordinates outside the documented closed progress interval."""
	if not 0 <= progress <= 1:
		raise ValueError('Progress must be between zero and one')
