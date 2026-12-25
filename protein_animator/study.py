"""Presentation data and camera directions for fixed-camera motion studies."""

# Standard Library
import re
import warnings
import dataclasses
import collections.abc

# Third-party modules
import numpy
import scipy.spatial.transform

# Local modules
import protein_animator.views as views
import protein_animator.landmarks as landmarks


Project = collections.abc.Callable[[numpy.ndarray], tuple[float, float]]


@dataclasses.dataclass(eq=False, frozen=True)
class Pin:
	"""Label a world point from a manually placed panel fraction (left, top)."""

	text: str
	point: numpy.ndarray
	at: tuple[float, float]
	color: str = '#16324A'


@dataclasses.dataclass(eq=False, frozen=True)
class Span:
	"""Draw a visual guide between two world points."""

	a: numpy.ndarray
	b: numpy.ndarray
	color: str = '#923660'


@dataclasses.dataclass(eq=False, frozen=True)
class Panel:
	"""A molecular view with native styling and optional focus, guides and backdrop."""

	atoms: landmarks.Atoms
	rules: list[dict]
	pins: tuple[Pin, ...] = ()
	spans: tuple[Span, ...] = ()
	focus: list[dict] | None = None
	wash: float = 0.0
	backdrop: collections.abc.Callable[[Project, tuple[int, int]], str] | None = None


@dataclasses.dataclass(eq=False, frozen=True)
class State:
	"""A named pose with a source label, teaching answer and inset note."""

	name: str
	source: str
	caption: str
	detail: str
	main: Panel
	inset: Panel


@dataclasses.dataclass(eq=False, frozen=True)
class Study:
	"""Experimental poses with fixed cameras and optional endpoint interpolation."""

	slug: str
	title: str
	question: str
	detail_title: str
	angles: tuple[float, float, float]
	states: tuple[State, ...]
	evidence: dict
	inset_angles: tuple[float, float, float] | None = None
	interpolate: collections.abc.Callable[[float], State] | None = None


#============================================
def angles(toward: tuple, up: tuple) -> tuple[float, float, float]:
	"""Return native XYZ angles in degrees from world-space eye and up directions."""
	eye = numpy.asarray(toward, dtype=float)
	vertical = numpy.asarray(up, dtype=float)
	if eye.shape != (3,) or vertical.shape != (3,) or not numpy.isfinite([eye, vertical]).all():
		raise ValueError('Camera directions must be finite Cartesian triplets')
	eye_length = numpy.linalg.norm(eye)
	up_length = numpy.linalg.norm(vertical)
	if eye_length == 0 or up_length == 0:
		raise ValueError('Camera directions must be nonzero')
	eye = eye / eye_length
	right = numpy.cross(vertical / up_length, eye)
	right_length = numpy.linalg.norm(right)
	if right_length <= numpy.finfo(float).eps:
		raise ValueError('Camera eye and up directions must be nonparallel')
	right = right / right_length
	down = numpy.cross(right, eye)
	# Native X points down, Y points right and greater Z is nearer the viewer.
	rotation = scipy.spatial.transform.Rotation.from_matrix([down, right, eye])
	with warnings.catch_warnings():
		# At Euler singularities SciPy still returns an equivalent rotation.
		warnings.filterwarnings('ignore', message='Gimbal lock detected', category=UserWarning)
		x, y, z = rotation.as_euler('XYZ', degrees=True)
	return float(x), float(y), float(z)


#============================================
def paint(color: str, radius: float, *, chain: str | None = None,
	start: int | None = None, end: int | None = None, **selector: object) -> dict:
	"""Build a native paint rule from a hex color and optional author chain and range."""
	if re.fullmatch(r'#[0-9a-fA-F]{6}', color) is None:
		raise ValueError(f'Expected a #RRGGBB color, got {color!r}')
	rgb = [value / 255 for value in bytes.fromhex(color[1:])]
	if chain is not None:
		selector['chain'] = {'namespace': 'author', 'id': chain}
	if start is not None or end is not None:
		if start is None or end is None or start > end or 'residue_range' in selector:
			raise ValueError('Specify one inclusive residue range with both start and end')
		selector['residue_range'] = {'namespace': 'author', **views.segment(start, end)}
	rule = views.paint(rgb, radius=radius, **selector)
	return rule
