"""Select, register, and hand off measured atoms from a single deposited structure."""

# Standard Library
import re
import pathlib
import tempfile
import dataclasses
import collections.abc

# PIP3 modules
import numpy
import Bio.PDB.mmcifio
import Bio.PDB.MMCIF2Dict

# Local modules
import protein_animator.morph as morph
import protein_animator.native as native
import protein_animator.inputs as inputs

COORDINATE_FIELDS = ('_atom_site.Cartn_x', '_atom_site.Cartn_y', '_atom_site.Cartn_z')
MISSING = ('', '.', '?')


@dataclasses.dataclass(frozen=True, slots=True)
class Atom:
	"""One source atom-site row with separate author and label identities."""

	chain: str
	label: str
	number: int
	insert: str
	component: str
	name: str
	element: str
	alt: str
	occupancy: float
	position: int | None
	polymer: bool
	id: str
	row: int

	@property
	def residue(self) -> tuple[str, int, str, str]:
		"""Return the insertion-aware author residue identity."""
		result = (self.chain, self.number, self.insert, self.component)
		return result


@dataclasses.dataclass(frozen=True, eq=False)
class Atoms:
	"""Ordered atoms and Cartesian coordinates from one source file."""

	source: pathlib.Path
	digest: str
	atoms: tuple[Atom, ...]
	xyz: numpy.ndarray
	_source_fields: dict[str, list[str]] = dataclasses.field(repr=False)
	_polymer_entities: tuple[str, ...] = dataclasses.field(repr=False)

	#============================================
	def __post_init__(self) -> None:
		coordinates = numpy.array(self.xyz, dtype=float, copy=True)
		if not self.atoms or coordinates.shape != (len(self.atoms), 3):
			raise ValueError('A nonempty atom selection needs one Cartesian triplet per atom')
		if not numpy.isfinite(coordinates).all():
			raise ValueError('Atom coordinates must be finite')
		coordinates.setflags(write=False)
		object.__setattr__(self, 'xyz', coordinates)

	#============================================
	def select(self, predicate: collections.abc.Callable[[Atom], bool]) -> 'Atoms':
		"""Select measured atoms in their current order."""
		return self.take(index for index, atom in enumerate(self.atoms) if predicate(atom))

	#============================================
	def point(self, predicate: collections.abc.Callable[[Atom], bool]) -> numpy.ndarray:
		"""Return the position of exactly one selected atom."""
		indices = [index for index, atom in enumerate(self.atoms) if predicate(atom)]
		if len(indices) != 1:
			raise ValueError(f'Expected one atom in {self.source.name}, found {len(indices)}')
		return self.xyz[indices[0]]

	#============================================
	def take(self, indices: collections.abc.Iterable[int]) -> 'Atoms':
		"""Return a nonempty subset in caller-supplied index order."""
		rows = tuple(indices)
		coordinates = self.xyz[numpy.array(rows, dtype=int)]
		atoms = tuple(self.atoms[row] for row in rows)
		result = dataclasses.replace(self, atoms=atoms, xyz=coordinates)
		return result

	#============================================
	def moved(self, xyz: numpy.ndarray) -> 'Atoms':
		"""Replace coordinate positions while retaining identities and provenance."""
		return dataclasses.replace(self, xyz=xyz)

	#============================================
	def match(self, other: 'Atoms',
		key: collections.abc.Callable[[Atom], collections.abc.Hashable],
	) -> tuple['Atoms', 'Atoms']:
		"""Join on unique caller-supplied keys, preserving the reference order."""
		left = _index(self, key)
		right = _index(other, key)
		shared = tuple(identity for identity in left if identity in right)
		if not shared:
			raise ValueError(f'No matching atoms in {self.source.name} and {other.source.name}')
		result = (self.take(left[identity] for identity in shared),
			other.take(right[identity] for identity in shared))
		return result

	#============================================
	def write(self, path: pathlib.Path) -> None:
		"""Write a verified derived mmCIF in selection order."""
		if path.resolve() == self.source.resolve():
			raise ValueError(f'Cannot replace deposited input {self.source}')
		_check_conformers(self.atoms)
		fields = {
			field: [values[atom.row] for atom in self.atoms]
			for field, values in self._source_fields.items() if field not in COORDINATE_FIELDS
		}
		data = {'data_': 'motion_landmarks', '_entry.id': ['motion_landmarks'], **fields}
		entities = set(fields['_atom_site.label_entity_id'])
		polymers = [entity for entity in self._polymer_entities if entity in entities]
		if polymers:
			data['_entity_poly.entity_id'] = polymers
		for axis, field in enumerate(COORDINATE_FIELDS):
			data[field] = [f'{value:.6f}' for value in self.xyz[:, axis]]
		writer = Bio.PDB.mmcifio.MMCIFIO()
		writer.set_dict(data)
		path.parent.mkdir(parents=True, exist_ok=True)
		with tempfile.TemporaryDirectory(dir=path.parent, prefix='.landmarks-') as directory:
			candidate = pathlib.Path(directory) / path.name
			writer.save(str(candidate))
			readback = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(candidate))
			for field, values in fields.items():
				if readback[field] != values:
					raise ValueError(f'CIF write changed atom order or deposited field {field}')
			if readback.get('_entity_poly.entity_id', []) != polymers:
				raise ValueError('CIF write changed polymer classification')
			coordinates = numpy.array([readback[field] for field in COORDINATE_FIELDS],
				dtype=float).T
			if coordinates.shape != self.xyz.shape or not numpy.allclose(
				coordinates, self.xyz, rtol=0, atol=1e-6
			):
				raise ValueError('CIF write changed coordinates beyond 1e-6 Angstrom')
			candidate.replace(path)


#============================================
def _index(atoms: Atoms, key: collections.abc.Callable[[Atom], collections.abc.Hashable],
) -> dict[collections.abc.Hashable, int]:
	"""Index ordered atoms without conflating sites or alternate coordinates."""
	result = {}
	for index, atom in enumerate(atoms.atoms):
		identity = key(atom)
		if identity in result:
			raise ValueError(f'Ambiguous atom key {identity!r} in {atoms.source.name}')
		result[identity] = index
	return result


#============================================
def _check_conformers(atoms: tuple[Atom, ...]) -> None:
	"""Require a single coordinate at each site and a coherent residue alternate."""
	sites = set()
	alternates = {}
	for atom in atoms:
		# Label chains distinguish symmetry copies and separate nonpolymer groups.
		residue = (atom.label, atom.number, atom.insert)
		site = (*residue, atom.name)
		if site in sites:
			raise ValueError(f'Ambiguous atom site {site!r}. Select one alternate explicitly')
		sites.add(site)
		# The native renderer retains only one alternate per structural residue.
		if atom.alt and alternates.setdefault(residue, atom.alt) != atom.alt:
			raise ValueError(f'Mixed alternates at residue {residue!r}. Select one alternate')


#============================================
def read(code: str, *, assembly: bool = False) -> Atoms:
	"""Read model 1 heavy atoms of positive occupancy, retaining possible alternates."""
	code = code.upper()
	if re.fullmatch(r'[0-9][A-Z0-9]{3}', code) is None:
		raise ValueError(f'Expected a four-character PDB accession, got {code!r}')
	companion = native.ROOT / 'output' / 'inputs' / f'{code}.cif'
	if assembly:
		source = companion.with_name(f'{code}-assembly1.cif')
		data, coordinates = inputs.read_assembly(source, code, companion)
	else:
		source = companion
		data, coordinates = inputs.read_cif(source, code)
	fields = {field: values for field, values in data.items() if field.startswith('_atom_site.')}
	polymers = tuple(data.get('_entity_poly.entity_id', []))
	atoms = tuple(_read_atoms(fields, set(polymers)))
	selection = coordinates[numpy.array([atom.row for atom in atoms], dtype=int)]
	result = Atoms(source, native.sha256(source), atoms, selection, fields, polymers)
	return result


#============================================
def _read_atoms(fields: dict[str, list[str]], polymers: set[str],
) -> collections.abc.Iterator[Atom]:
	"""Expose typed identities without rewriting any of the saved input values."""
	columns = {field.removeprefix('_atom_site.'): values for field, values in fields.items()}
	for row, source_id in enumerate(columns['id']):
		element = columns['type_symbol'][row]
		if int(columns['pdbx_PDB_model_num'][row]) != 1 or element.upper() in ('H', 'D', 'T'):
			continue
		occupancy = float(columns['occupancy'][row])
		if not numpy.isfinite(occupancy):
			raise ValueError(f'Non-finite occupancy at atom {source_id}')
		if occupancy <= 0:
			continue
		chain = columns['auth_asym_id'][row]
		label = columns['label_asym_id'][row]
		insert = columns['pdbx_PDB_ins_code'][row]
		component = columns['label_comp_id'][row]
		name = columns['label_atom_id'][row]
		alt = columns['label_alt_id'][row]
		position = columns['label_seq_id'][row]
		if any(value in MISSING for value in (chain, label, component, name, element, source_id)):
			raise ValueError(f'Incomplete identity at atom-site row {row}')
		yield Atom(
			chain=chain,
			label=label,
			number=int(columns['auth_seq_id'][row]),
			insert='' if insert in MISSING else insert,
			component=component,
			name=name,
			element=element,
			alt='' if alt in MISSING else alt,
			occupancy=occupancy,
			position=None if position in MISSING else int(position),
			polymer=columns['label_entity_id'][row] in polymers,
			id=source_id,
			row=row,
		)


@dataclasses.dataclass(frozen=True, eq=False)
class Registration:
	"""A rigid fit with row-vector transform xyz @ rotation + translation."""

	atoms: Atoms
	rotation: numpy.ndarray
	translation: numpy.ndarray
	rmsd: float


#============================================
def rmsd(first: numpy.ndarray, second: numpy.ndarray) -> float:
	"""Return the root mean squared distance between paired Cartesian rows."""
	if first.shape != second.shape or first.ndim != 2 or first.shape[1] != 3 or not len(first):
		raise ValueError('RMSD needs equally sized nonempty N by 3 coordinate arrays')
	difference = numpy.subtract(first, second, dtype=float)
	result = float(numpy.sqrt(numpy.mean(numpy.sum(difference ** 2, axis=1))))
	return result


#============================================
def fit(mobile: Atoms, *, moving_anchors: Atoms, fixed_anchors: Atoms) -> Registration:
	"""Fit paired anchors in their supplied order and transform all mobile atoms."""
	if mobile.source != moving_anchors.source or mobile.digest != moving_anchors.digest:
		raise ValueError('Moving anchors must come from the mobile source')
	moving = moving_anchors.xyz
	fixed = fixed_anchors.xyz
	if moving.shape != fixed.shape:
		raise ValueError('Registration needs equally sized ordered anchor selections')
	moving_center = moving.mean(axis=0)
	fixed_center = fixed.mean(axis=0)
	rotation = morph.proper_rotation(moving, fixed)
	covariance = (moving - moving_center).T @ (fixed - fixed_center)
	if rotation is None or numpy.linalg.matrix_rank(covariance) < 2:
		raise ValueError('Registration needs at least three noncollinear, oriented anchor pairs')
	if not numpy.isclose(numpy.linalg.det(rotation), 1):
		raise ValueError('Registration produced an improper rotation')
	translation = fixed_center - moving_center @ rotation
	aligned = mobile.moved(mobile.xyz @ rotation + translation)
	anchor_rmsd = rmsd(moving @ rotation + translation, fixed)
	rotation.setflags(write=False)
	translation.setflags(write=False)
	return Registration(aligned, rotation, translation, anchor_rmsd)
