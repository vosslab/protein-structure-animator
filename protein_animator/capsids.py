"""Render synchronized symmetry tours of reviewed icosahedral coat selections."""

import pathlib
import dataclasses

import protein_animator.views as views
import protein_animator.icosahedral as icosahedral
import protein_animator.capsid_shell as capsid_shell

FPS = 20
HOLD = 32
TURNS = (50, 34, 60)
IMAGE_MAX_SIDE = 420


@dataclasses.dataclass(frozen=True)
class Capsid:
	"""Store a reviewed capsid's identity and ordered Caspar-Klug lattice steps.

	The ordered steps encode triangulation and lattice class. Class III also records
	the direction of the turn from h to k as seen from outside the coat.
	"""

	code: str
	name: str
	file_label: str
	h: int
	k: int
	pseudo: bool = False
	hand: str | None = None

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
def build(binary: pathlib.Path, capsid: Capsid, colors: dict[str, str], radius: float) -> None:
	"""Draw model 1 C-alpha sites from assembly 1 with colors grouped by label chain."""
	shell = capsid_shell.load(capsid.code, ''.join(colors))
	rules = []
	for chains, color in colors.items():
		rgb = [value / 255 for value in bytes.fromhex(color)]
		for chain in chains:
			selector = {'chain': {'namespace': 'label', 'id': chain}, 'kind': 'polymer',
				'atom_name': 'CA'}
			rules.append({'selector': selector, 'color': rgb, 'radius': radius, 'omit': False})
	rules.append({'selector': {}, 'omit': True})
	poses = icosahedral.tour(shell.rotations, HOLD, TURNS)
	axis_frames = {}
	for i, (_, fold) in enumerate(poses):
		if fold is not None:
			axis_frames.setdefault(str(fold), i)
	frames = [views.View(angles, rules) for angles, _ in poses]
	# Leave 30 pixels for outlines and keep all visible surfaces behind the clipping plane.
	extent = shell.radius + radius
	framing = (shell.center, 290 / extent, extent + 1)
	selection = {'selected_atoms': len(shell.rotations) * sum(shell.counts.values()),
		'asu_counts': shell.counts, 'T': capsid.t, 'center': shell.center.tolist(),
		'axis_frames': axis_frames}
	if capsid.pseudo:
		selection['pseudo'] = True
	out = views.ROOT / 'output/showcase' / capsid.code
	views.render_framed_views(binary, shell.source, frames, out, FPS, framing,
		selection=selection, assembly='1', image_max_side=IMAGE_MAX_SIDE,
		output_stem=out.parent / capsid.media_path)
