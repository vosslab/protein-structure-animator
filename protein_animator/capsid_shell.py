"""Read source selections and framing for the reviewed icosahedral shells."""

# Standard Library
import pathlib
import dataclasses

# PIP3 modules
import numpy
import Bio.PDB.MMCIF2Dict

# Local repo modules
import protein_animator.structures


_ASSEMBLY_OPERATION_IDS = tuple(str(number) for number in range(1, 61))


@dataclasses.dataclass(frozen=True)
class Shell:
	"""Keep assembly framing and absolute C-alpha means by label and operation ID."""

	source: pathlib.Path
	rotations: numpy.ndarray
	center: numpy.ndarray
	radius: float
	counts: dict[str, int]
	copy_centers: dict[tuple[str, int], numpy.ndarray]


#============================================
def _has_shell_operations(expression: str) -> bool:
	"""Check for one range or list naming each required operation once."""
	expression = expression.strip()
	if expression.startswith('(') and expression.endswith(')'):
		expression = expression[1:-1]
	if '-' in expression:
		bounds = tuple(bound.strip() for bound in expression.split('-'))
		return bounds == (_ASSEMBLY_OPERATION_IDS[0], _ASSEMBLY_OPERATION_IDS[-1])
	ids = [operation.strip() for operation in expression.split(',')]
	return len(ids) == len(_ASSEMBLY_OPERATION_IDS) and set(ids) == set(_ASSEMBLY_OPERATION_IDS)


#============================================
def _operations(data: dict, code: str) -> tuple[numpy.ndarray, numpy.ndarray]:
	"""Read assembly operations 1 through 60 without adjusting deposit precision."""
	prefix = '_pdbx_struct_oper_list.'
	ids = data[prefix + 'id']
	if any(ids.count(operation) != 1 for operation in _ASSEMBLY_OPERATION_IDS):
		raise ValueError(f'{code} needs exactly one row for each assembly operation 1 through 60')
	rows = [ids.index(operation) for operation in _ASSEMBLY_OPERATION_IDS]
	matrix_fields = [f'{prefix}matrix[{i}][{j}]' for i in (1, 2, 3) for j in (1, 2, 3)]
	vector_fields = [f'{prefix}vector[{i}]' for i in (1, 2, 3)]
	rotations = numpy.array([[data[field][row] for field in matrix_fields] for row in rows],
		dtype=float).reshape(60, 3, 3)
	translations = numpy.array([[data[field][row] for field in vector_fields] for row in rows],
		dtype=float)
	if not numpy.isfinite(rotations).all() or not numpy.isfinite(translations).all():
		raise ValueError(f'{code} has non-finite assembly operations')
	return rotations, translations


#============================================
def _chain_ca_coordinates(data: dict, code: str, chains: str) -> dict[str, numpy.ndarray]:
	"""Select unambiguous model 1 polymer C-alpha sites by label chain."""
	fields = ('label_asym_id', 'label_entity_id', 'pdbx_PDB_model_num', 'auth_atom_id',
		'label_atom_id', 'label_alt_id', 'occupancy', 'Cartn_x', 'Cartn_y', 'Cartn_z')
	rows = zip(*(data['_atom_site.' + field] for field in fields), strict=True)
	polymer_entities = set(data['_entity_poly.entity_id'])
	points = {chain: [] for chain in chains}
	for chain, entity, model, author_name, label_name, alt, occupancy, x, y, z in rows:
		if chain not in points or entity not in polymer_entities or model != '1':
			continue
		if 'CA' not in (author_name, label_name):
			continue
		if author_name != label_name or alt not in ('.', '?') or float(occupancy) != 1:
			raise ValueError(f'{code} label chain {chain} has an unsupported C-alpha site')
		points[chain].append((x, y, z))
	missing = [chain for chain, chain_points in points.items() if not chain_points]
	if missing:
		raise ValueError(f'{code} has no model 1 polymer C-alpha sites for label chains {missing}')
	coordinates = {chain: numpy.array(sites, dtype=float) for chain, sites in points.items()}
	if any(not numpy.isfinite(sites).all() for sites in coordinates.values()):
		raise ValueError(f'{code} has non-finite C-alpha coordinates')
	return coordinates


#============================================
def load(code: str, chains: str) -> Shell:
	"""Frame assembly 1 for selected single-character label chains, such as 'DEF'."""
	if not chains or len(set(chains)) != len(chains):
		raise ValueError('Select a nonempty string of unique single-character label chains')
	source = protein_animator.structures.original(code)
	data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(source))
	prefix = '_pdbx_struct_assembly_gen.'
	rows = zip(data[prefix + 'assembly_id'], data[prefix + 'oper_expression'],
		data[prefix + 'asym_id_list'], strict=True)
	assembly = [(expression, labels) for assembly_id, expression, labels in rows if assembly_id == '1']
	if len(assembly) != 1 or not _has_shell_operations(assembly[0][0]):
		raise ValueError(f'{code} needs one assembly 1 row with operations 1 through 60, each once')
	missing = set(chains).difference(assembly[0][1].split(','))
	if missing:
		raise ValueError(f'{code} assembly 1 does not contain label chains {sorted(missing)}')
	rotations, translations = _operations(data, code)
	coordinates = _chain_ca_coordinates(data, code, chains)
	# Average the images of the origin to find the common icosahedral center.
	center = translations.mean(axis=0)
	center_errors = numpy.linalg.norm(rotations @ center + translations - center, axis=1)
	# Allow affine rounding up to one last-place step in the deposited site coordinates.
	if center_errors.max() > 0.001:
		raise ValueError(f'{code} assembly 1 operations disagree on the common center')
	# Expand one chain at a time for the bounding radius and the mean of each copy.
	counts = {}
	copy_centers = {}
	radius = 0.0
	for chain, sites in coordinates.items():
		counts[chain] = len(sites)
		copies = sites @ rotations.transpose(0, 2, 1) + translations[:, None, :]
		radius = max(radius, float(numpy.linalg.norm(copies - center, axis=2).max()))
		for operation, mean in enumerate(copies.mean(axis=1), start=1):
			copy_centers[chain, operation] = mean
	result = Shell(source, rotations, center, radius, counts, copy_centers)
	return result
