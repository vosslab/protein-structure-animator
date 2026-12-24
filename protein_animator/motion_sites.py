"""Read, subset, and write polymer C-alpha motion sites."""

# Standard Library
import dataclasses
import os
import pathlib

# PIP3 modules
import Bio.PDB.MMCIF2Dict
import Bio.PDB.mmcifio
import numpy

COORDINATE_FIELDS = ('_atom_site.Cartn_x', '_atom_site.Cartn_y', '_atom_site.Cartn_z')


#============================================
def _missing(value: str) -> str:
	"""Return one stable spelling for an absent mmCIF value."""
	result = '' if value in ('.', '?') else value
	return result


#============================================
def _atom_fields(data: dict) -> tuple[tuple[str, ...], int]:
	"""Return complete atom-site columns after checking their common row count."""
	fields = tuple(key for key in data if key.startswith('_atom_site.'))
	if not fields:
		raise ValueError('mmCIF has no atom-site loop')
	count = len(data['_atom_site.id'])
	for field in fields:
		if len(data[field]) != count:
			raise ValueError(f'Uneven atom-site column {field}')
	result = (fields, count)
	return result


#============================================
def _keys(data: dict, rows: tuple[int, ...]) -> tuple[tuple[str, int, str, str], ...]:
	"""Make deposited author-residue keys without collapsing insertion codes."""
	result = []
	for row in rows:
		chain = data['_atom_site.auth_asym_id'][row]
		component = data['_atom_site.label_comp_id'][row]
		try:
			sequence = int(data['_atom_site.auth_seq_id'][row])
		except (TypeError, ValueError) as error:
			raise ValueError('Invalid C-alpha author residue identity') from error
		if not chain or not component:
			raise ValueError('Invalid C-alpha author residue identity')
		key = (chain, sequence, _missing(data['_atom_site.pdbx_PDB_ins_code'][row]), component)
		result.append(key)
	keys = tuple(result)
	if len(set(keys)) != len(keys):
		raise ValueError('Ambiguous C-alpha identity or alternate conformer')
	return keys


#============================================
def _selected_rows(data: dict, chains: tuple[str, ...]) -> tuple[int, ...]:
	"""Select first-model polymer C-alpha rows with one canonical conformer.

	When an author residue has multiple C-alpha alternate conformers, retain the
	highest-occupancy row and use its lexical alternate ID to break a tie.
	"""
	if not chains or len(set(chains)) != len(chains):
		raise ValueError('Motion chains must be a nonempty, unique tuple')
	fields, count = _atom_fields(data)
	required = (
		'_atom_site.label_atom_id', '_atom_site.label_entity_id', '_atom_site.auth_asym_id',
		'_atom_site.auth_seq_id', '_atom_site.label_comp_id', '_atom_site.label_alt_id',
		'_atom_site.pdbx_PDB_ins_code',
		'_atom_site.occupancy', '_atom_site.pdbx_PDB_model_num',
	)
	for field in required:
		if field not in fields:
			raise ValueError(f'Missing required atom-site field {field}')
	if '_entity_poly.entity_id' not in data:
		raise ValueError('mmCIF has no polymer-entity classification')
	polymer_entities = set(data['_entity_poly.entity_id'])
	candidates = []
	for row in range(count):
		if data['_atom_site.label_atom_id'][row] != 'CA':
			continue
		if data['_atom_site.label_entity_id'][row] not in polymer_entities:
			continue
		if data['_atom_site.auth_asym_id'][row] not in chains:
			continue
		occupancy = float(data['_atom_site.occupancy'][row])
		if not numpy.isfinite(occupancy) or occupancy <= 0:
			continue
		if int(data['_atom_site.pdbx_PDB_model_num'][row]) != 1:
			continue
		candidates.append(row)
	by_key = {}
	for row in candidates:
		key = _keys(data, (row,))[0]
		if key not in by_key:
			by_key[key] = []
		by_key[key].append(row)
	rows = []
	for key, alternate_rows in by_key.items():
		if len(alternate_rows) == 1:
			rows.append(alternate_rows[0])
			continue
		alternate_ids = tuple(data['_atom_site.label_alt_id'][row] for row in alternate_rows)
		if any(alt_id in ('', '.', '?') for alt_id in alternate_ids):
			raise ValueError(f'Ambiguous C-alpha alternate conformer {key}')
		if len(set(alternate_ids)) != len(alternate_ids):
			raise ValueError(f'Ambiguous C-alpha alternate conformer {key}')
		# Occupancy establishes the preferred conformer; lexical alternate IDs are stable ties.
		row = sorted(alternate_rows,
			key=lambda item: (-float(data['_atom_site.occupancy'][item]),
				data['_atom_site.label_alt_id'][item]))[0]
		rows.append(row)
	rows.sort()
	result = tuple(rows)
	selected_chains = {data['_atom_site.auth_asym_id'][row] for row in result}
	missing = tuple(chain for chain in chains if chain not in selected_chains)
	if missing:
		raise ValueError(f'Missing selected motion chains {missing}')
	return result


#============================================
def _coordinates(data: dict, rows: tuple[int, ...]) -> numpy.ndarray:
	"""Return finite Cartesian coordinates for selected atom-site rows."""
	values = [[data[field][row] for field in COORDINATE_FIELDS] for row in rows]
	result = numpy.array(values, dtype=float)
	if result.shape != (len(rows), 3) or not numpy.isfinite(result).all():
		raise ValueError('Non-finite C-alpha coordinates')
	return result


#============================================
@dataclasses.dataclass(frozen=True)
class Sites:
	"""Ordered C-alpha identities, coordinates, and retained atom-site rows."""

	keys: tuple[tuple[str, int, str, str], ...]
	xyz: numpy.ndarray
	_atoms: dict

	#============================================
	def matched_keys(self, other: 'Sites') -> tuple[tuple, tuple]:
		"""Return deposited author keys at shared polymer label positions.

		The labels identify equivalent polymer positions even when deposits use
		different author residue numbers. Returned keys retain the deposited
		author numbering and insertion codes for each structure.
		"""
		reference_positions = _label_positions(self)
		other_positions = _label_positions(other)
		reference_keys = []
		other_keys = []
		for position, reference_key in reference_positions.items():
			if position not in other_positions:
				continue
			reference_keys.append(reference_key)
			other_keys.append(other_positions[position])
		result = (tuple(reference_keys), tuple(other_keys))
		return result

	def subset(self, keys: tuple[tuple[str, int, str, str], ...]) -> 'Sites':
		"""Return requested C-alpha sites in caller-provided identity order."""
		if len(set(keys)) != len(keys):
			raise ValueError('Requested motion-site identities are not unique')
		positions = {key: index for index, key in enumerate(self.keys)}
		missing = tuple(key for key in keys if key not in positions)
		if missing:
			raise ValueError(f'Missing requested motion-site identities {missing}')
		rows = tuple(positions[key] for key in keys)
		atoms = {field: tuple(values[row] for row in rows)
			for field, values in self._atoms.items()}
		xyz = self.xyz[list(rows)].copy()
		result = Sites(keys, xyz, atoms)
		return result

	#============================================
	def write(self, path: pathlib.Path, xyz: numpy.ndarray) -> None:
		"""Write minimal C-alpha mmCIF and independently verify its handoff."""
		coordinates = numpy.asarray(xyz, dtype=float)
		if coordinates.shape != self.xyz.shape or not numpy.isfinite(coordinates).all():
			raise ValueError('Written C-alpha coordinates must be finite and match the site shape')
		atoms = {field: list(values) for field, values in self._atoms.items()}
		for column, field in enumerate(COORDINATE_FIELDS):
			atoms[field] = [f'{value:.6f}' for value in coordinates[:, column]]
		# Preserve the polymer classification that read() needs for generated motion frames.
		entities = sorted(set(atoms['_atom_site.label_entity_id']))
		path.parent.mkdir(parents=True, exist_ok=True)
		temporary = path.with_suffix(path.suffix + '.tmp')
		writer = Bio.PDB.mmcifio.MMCIFIO()
		writer.set_dict({
			'data_': 'motion_sites',
			'_entity_poly.entity_id': entities,
			**atoms,
		})
		writer.save(str(temporary))
		readback = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(temporary))
		for field, values in self._atoms.items():
			if field not in readback:
				raise ValueError(f'Writer lost atom-site field {field}')
			if field not in COORDINATE_FIELDS and readback[field] != list(values):
				raise ValueError(f'Writer changed atom-site field {field}')
		rows = tuple(range(len(self.keys)))
		if _keys(readback, rows) != self.keys:
			raise ValueError('Writer changed C-alpha identity or order')
		if not numpy.allclose(_coordinates(readback, rows), coordinates, rtol=0, atol=1e-6):
			raise ValueError('Writer changed C-alpha coordinates beyond 1e-6 Angstrom')
		os.replace(temporary, path)


#============================================
def _label_positions(sites: Sites) -> dict[tuple[str, int, str], tuple[str, int, str, str]]:
	"""Map unambiguous author-chain polymer labels to deposited author keys."""
	fields = ('_atom_site.label_seq_id', '_atom_site.label_comp_id')
	for field in fields:
		if field not in sites._atoms:
			raise ValueError(f'Missing required label field {field}')
		if len(sites._atoms[field]) != len(sites.keys):
			raise ValueError(f'Uneven motion-site label field {field}')
	positions = {}
	chain_positions = set()
	for index, author_key in enumerate(sites.keys):
		author_chain = author_key[0]
		label_sequence = sites._atoms['_atom_site.label_seq_id'][index]
		component = sites._atoms['_atom_site.label_comp_id'][index]
		if not author_chain or author_chain in ('.', '?'):
			raise ValueError('Invalid C-alpha author chain for label matching')
		if not component or component in ('.', '?'):
			raise ValueError('Invalid C-alpha label component for label matching')
		if label_sequence in ('', '.', '?'):
			raise ValueError('Invalid C-alpha label sequence for label matching')
		try:
			sequence = int(label_sequence)
		except (TypeError, ValueError) as error:
			raise ValueError('Invalid C-alpha label sequence for label matching') from error
		chain_position = (author_chain, sequence)
		if chain_position in chain_positions:
			raise ValueError('Ambiguous C-alpha author-chain label position')
		chain_positions.add(chain_position)
		position = (author_chain, sequence, component)
		positions[position] = author_key
	return positions


#============================================
def read(source: pathlib.Path, chains: tuple[str, ...]) -> Sites:
	"""Read structural polymer C-alpha sites for requested author chains."""
	data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(source))
	rows = _selected_rows(data, chains)
	keys = _keys(data, rows)
	xyz = _coordinates(data, rows)
	atoms = {field: tuple(data[field][row] for row in rows)
		for field in _atom_fields(data)[0]}
	result = Sites(keys, xyz, atoms)
	return result
