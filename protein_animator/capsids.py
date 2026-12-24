"""Render synchronized symmetry tours of reviewed icosahedral coat selections."""

import json
import pathlib
import dataclasses

import protein_animator.tour as tour
import protein_animator.views as views
import protein_animator.native as native
import protein_animator.icosahedral as icosahedral
import protein_animator.capsid_shell as capsid_shell

TOUR = tour.Tour(stops=((5, 50), (2, 34), (3, 60)), hold_frames=32, fps=20)
AXIS_FEATURES = {5: 'Vertex', 2: 'Edge midpoint', 3: 'Face center'}
OUT = native.ROOT / 'output/showcase'
IMAGE_MAX_SIDE = 420


@dataclasses.dataclass(frozen=True)
class Capsid:
	"""Store a reviewed capsid's identity, lattice, coat selection and teaching prompt.

	The ordered steps encode triangulation and lattice class. Class III also records
	the direction of the turn from h to k as seen from outside the coat.
	Color keys group single-character label chains that share a hex RGB color.
	"""

	code: str
	name: str
	file_label: str
	h: int
	k: int
	colors: dict[str, str]
	prompt: str
	pseudo: bool = False
	hand: str | None = None
	radius: float = 3.7

	#============================================
	def __post_init__(self) -> None:
		if self.h <= 0 or not 0 <= self.k <= self.h:
			raise ValueError('Capsid lattice steps require h > 0 and 0 <= k <= h')
		if self.lattice_class == 'III':
			if self.hand not in ('left', 'right'):
				raise ValueError('Class III requires left or right lattice handedness')
		elif self.hand is not None:
			raise ValueError('Lattice handedness applies only to Class III')

	#============================================
	@property
	def t(self) -> int:
		"""Compute the triangulation number from the lattice steps."""
		triangulation = self.h * self.h + self.h * self.k + self.k * self.k
		return triangulation

	#============================================
	@property
	def lattice_class(self) -> str:
		"""Identify the lattice class from the relation between the two steps."""
		if self.k == 0:
			return 'I'
		if self.h == self.k:
			return 'II'
		return 'III'

	#============================================
	@property
	def class_label(self) -> str:
		"""Format the class with the skew direction where applicable."""
		label = f'Class {self.lattice_class}'
		if self.hand is not None:
			label += f' \u00b7 {self.hand} skew'
		return label

	#============================================
	@property
	def label(self) -> str:
		"""Format the triangulation number for a gallery label."""
		prefix = 'pseudo-T' if self.pseudo else 'T'
		label = f'{prefix} = {self.t}'
		return label

	#============================================
	@property
	def media_path(self) -> pathlib.Path:
		"""Name the delivery files relative to the showcase directory, without a suffix."""
		prefix = 'pT' if self.pseudo else 'T'
		name = f'{prefix}{self.t:02d}_{self.file_label}_{self.code}'
		path = pathlib.Path('capsids') / name
		return path


#============================================
def axis_frames() -> dict[str, int]:
	"""Return the first held frame for each axis, using the render record's string keys."""
	return {str(fold): start for fold, start in TOUR.starts.items()}


#============================================
def read_completed_tour(capsid: Capsid) -> dict:
	"""Read the completion record and check its schedule and native canvas crop."""
	code = capsid.code
	path = OUT / code / 'render.json'
	if not path.is_file():
		raise FileNotFoundError(f'{code} needs a completed tour with {path}')
	record = json.loads(path.read_text())
	actual = (record['T'], record.get('pseudo', False), record['frames'], record['fps'],
		record['axis_frames'])
	expected = (capsid.t, capsid.pseudo, TOUR.frame_count, TOUR.fps, axis_frames())
	if actual != expected:
		raise ValueError(
			f'{code} has incompatible triangulation, timing or symmetry stops. Rebuild its tour.')
	left, top, right, bottom = record['crop']
	if not (0 <= left < right <= native.CANVAS_SIZE and 0 <= top < bottom <= native.CANVAS_SIZE):
		raise ValueError(f'{code} tour crop extends beyond its native canvas')
	return record


#============================================
def build(binary: pathlib.Path, capsid: Capsid) -> None:
	"""Draw model 1 C-alpha sites from assembly 1 with colors grouped by label chain."""
	shell = capsid_shell.load(capsid.code, ''.join(capsid.colors))
	rules = []
	for chains, color in capsid.colors.items():
		rgb = [value / 255 for value in bytes.fromhex(color)]
		for chain in chains:
			selector = {'chain': {'namespace': 'label', 'id': chain}, 'kind': 'polymer',
				'atom_name': 'CA'}
			rules.append({'selector': selector, 'color': rgb, 'radius': capsid.radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	poses = TOUR.poses(icosahedral.symmetry_views(shell.rotations))
	frames = [views.View(angles, rules) for angles in poses]
	framing = native.sphere_framing(shell.center, shell.radius + capsid.radius)
	selection = {'selected_atoms': len(shell.rotations) * sum(shell.counts.values()),
		'asu_counts': shell.counts, 'T': capsid.t, 'center': shell.center.tolist(),
		'axis_frames': axis_frames()}
	if capsid.pseudo:
		selection['pseudo'] = True
	out = OUT / capsid.code
	views.render_framed_views(binary, shell.source, frames, out, TOUR.fps, framing,
		selection=selection, assembly='1', image_max_side=IMAGE_MAX_SIDE,
		output_stem=out.parent / capsid.media_path)
