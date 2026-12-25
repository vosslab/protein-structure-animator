"""Project study coordinates and native layers through one fixed orthographic camera."""

# Standard library
import pathlib
import dataclasses

# Third-party modules
import numpy
import PIL.Image

# Local modules
import protein_animator.views as views
import protein_animator.study as study
import protein_animator.native as native

# The native vector silhouette can extend by 1.55 x 4 pixels before antialiasing.
OUTLINE_MARGIN = 8
PANEL_FILL = 0.9


@dataclasses.dataclass(eq=False, frozen=True)
class Camera:
	"""Retain one native rotation, origin and scale for every pose in a panel."""
	angles: tuple[float, float, float]
	rotation: numpy.ndarray
	origin: numpy.ndarray
	center: numpy.ndarray
	scale: float
	depth: float
	size: tuple[int, int]
	canvas_size: int
	crop: tuple[int, int, int, int]

	#============================================
	def point(self, xyz: numpy.ndarray) -> tuple[float, float]:
		"""Map a world coordinate to the continuous x, y overlay position in the panel."""
		row, col, _ = (self.rotation @ xyz - self.center) * self.scale
		left, top, _, _ = self.crop
		x = float(col + self.canvas_size / 2 - left)
		y = float(row + self.canvas_size / 2 - top)
		return x, y

	#============================================
	def record(self) -> dict:
		"""Describe the fixed native transform and the final rectangular viewport."""
		record = {
			'projection': 'orthographic', 'angles_xyz_degrees': list(self.angles),
			'rotation_matrix': self.rotation.tolist(), 'origin_angstroms': self.origin.tolist(),
			'framing_center_angstroms': self.center.tolist(), 'pixels_per_angstrom': self.scale,
			'depth_angstroms': self.depth, 'size': list(self.size),
			'canvas': [self.canvas_size, self.canvas_size], 'crop': list(self.crop),
		}
		return record

	#============================================
	def render(self, binary: pathlib.Path, panel: study.Panel,
		stem: pathlib.Path) -> tuple[PIL.Image.Image, PIL.Image.Image | None]:
		"""Retain the source and native exposures and return registered RGBA layers."""
		stem.parent.mkdir(parents=True, exist_ok=True)
		source = stem.with_suffix('.cif')
		panel.atoms.write(source)
		scene = views.gallery_scene(assembly=None)
		scene.update(width=self.canvas_size, height=self.canvas_size, orientation=list(self.angles),
			framing={'center': self.center.tolist(), 'scale': self.scale, 'margin': OUTLINE_MARGIN},
			atom_rules=panel.rules)
		base = self._render_layer(binary, source, scene, stem, '')
		focus = None
		if panel.focus is not None:
			scene['atom_rules'] = panel.focus + [{'selector': {}, 'omit': True}]
			focus = self._render_layer(binary, source, scene, stem, '.focus')
		return base, focus

	#============================================
	def _render_layer(self, binary: pathlib.Path, source: pathlib.Path, scene: dict,
		stem: pathlib.Path, layer: str) -> PIL.Image.Image:
		"""Restore native coordinates before applying the shared panel crop."""
		settings = stem.with_suffix(f'{layer}.json')
		bounds = stem.with_suffix(f'{layer}.bounds.json')
		png = stem.with_suffix(f'{layer}.png')
		native.render_frame(binary, source, scene, settings, bounds, png)
		image = native.canvas_image(png, bounds, alpha=True, expected_size=self.canvas_size)
		box = image.getchannel('A').getbbox()
		left, top, right, bottom = self.crop
		if box is None or box[0] <= left or box[1] <= top or box[2] >= right or box[3] >= bottom:
			raise ValueError(
				f'Empty or clipped native exposure {png}: alpha bounds {box}, panel {self.crop}')
		return image.crop(self.crop)


#============================================
def fit(panels: list[study.Panel], angles: tuple[float, float, float],
	size: tuple[int, int]) -> Camera:
	"""Fit the rotated union of all poses, including their maximum display radius."""
	width, height = size
	half_extent = numpy.array([height, width]) * (PANEL_FILL / 2) - OUTLINE_MARGIN
	if not panels or numpy.any(half_extent <= 0):
		raise ValueError('A study camera needs at least one panel and room for native outlines')
	# Each rotated basis vector is a column of the native rotation matrix.
	rotation = numpy.column_stack([native.rotated(axis, list(angles)) for axis in numpy.eye(3)])
	if not numpy.isclose(numpy.linalg.det(rotation), 1):
		raise ValueError('Invalid study camera rotation')
	minima, maxima = [], []
	radius = native.DEFAULT_MAX_ATOM_RADIUS
	for panel in panels:
		points = panel.atoms.xyz @ rotation.T
		minima.append(points.min(axis=0))
		maxima.append(points.max(axis=0))
		for rule in (*panel.rules, *(panel.focus or [])):
			if rule.get('radius') is not None and not rule.get('omit'):
				radius = max(radius, rule['radius'])
	lower = numpy.min(minima, axis=0)
	upper = numpy.max(maxima, axis=0)
	midpoint = (lower + upper) / 2
	extent = (upper - lower) / 2 + radius
	origin = rotation.T @ midpoint
	scale = float(numpy.min(half_extent / extent[:2]))
	# Positive Z faces the viewer. Leave the nearest sphere behind the native clip plane.
	depth = float(extent[2] + 1)
	center = midpoint + [0, 0, depth]
	canvas_size = max(size)
	left, top = (canvas_size - width) // 2, (canvas_size - height) // 2
	crop = (left, top, left + width, top + height)
	camera = Camera(angles, rotation, origin, center, scale, depth, size, canvas_size, crop)
	return camera
