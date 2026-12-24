"""Check the reviewed inputs and verify the exact native coordinate handoff."""

# Standard Library
import re
import math
import pathlib
import tempfile
import dataclasses
import collections.abc

# PIP3 modules
import numpy
import Bio.PDB
import Bio.PDB.MMCIF2Dict

# Local repo modules
import protein_animator.native as native
import protein_animator.inputs as inputs
import protein_animator.delivery as delivery

ROOT = native.ROOT
RENDER_MODEL = 1
MISSING_CIF_VALUES = ('', '.', '?')


@dataclasses.dataclass(frozen=True, eq=False)
class Structure:
	"""The reviewed deposit revision and the selected model's rows in deposit order."""
	source: pathlib.Path
	out: pathlib.Path
	xyz: numpy.ndarray
	atoms: dict
	deposit: pathlib.Path
	deposit_sha256: str
	omissions: tuple[str, ...] = ()

	def prepare_native_input(self) -> str:
		"""Prepare the native input for rendering and return the hash of its verified bytes."""
		if self.source == self.deposit:
			if native.sha256(self.deposit) != self.deposit_sha256:
				raise ValueError(f'Deposit changed after selection: {self.deposit}. Reload the structure.')
			return self.deposit_sha256

		self.out.mkdir(parents=True, exist_ok=True)
		with tempfile.TemporaryDirectory(dir=self.out, prefix='.selected-') as directory:
			candidate = pathlib.Path(directory) / self.source.name
			writer = Bio.PDB.MMCIFIO()
			writer.set_dict({'data_': self.deposit.stem, **self.atoms})
			writer.save(str(candidate))
			readback = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(candidate))
			if any(readback.get(key) != values for key, values in self.atoms.items()):
				raise ValueError(f'Atom handoff changed for {self.deposit}')
			source_sha256 = native.sha256(candidate)
			delivery.invalidate_render(self.out)
			candidate.replace(self.source)
		return source_sha256

	def require_component(self, name: str, *, number: int | None = None, chain: str | None = None,
		element: str | None = None) -> numpy.ndarray:
		"""Return selected coordinates for a component, optionally scoped to an author site or element."""
		label_names = self.atoms['_atom_site.label_comp_id']
		author_names = self.atoms.get('_atom_site.auth_comp_id', label_names)
		selected = []
		for i in self._matching_rows(chain, element):
			author_name = author_names[i]
			component = label_names[i] if author_name in MISSING_CIF_VALUES else author_name
			if component == name and (number is None or self._author_number(i) == number):
				selected.append(i)
		if selected:
			coordinates = self.xyz[selected]
			return coordinates
		feature = name if number is None else f'{name} {number}'
		if chain is not None:
			feature += f' on author chain {chain}'
		if element is not None:
			feature += f' with element {element}'
		raise ValueError(f'{self.deposit} has no selected atoms for required component {feature}. '
			'Review the deposit and the builder selection.')

	def require_positions(self, numbers: collections.abc.Iterable[int], *, chain: str | None = None,
		element: str | None = None) -> None:
		"""Require selected atoms at each highlighted author residue number."""
		present = {self._author_number(i) for i in self._matching_rows(chain, element)}
		missing = sorted(set(numbers) - present)
		if missing:
			feature = ', '.join(map(str, missing))
			if chain is not None:
				feature += f' on author chain {chain}'
			if element is not None:
				feature += f' with element {element}'
			raise ValueError(f'{self.deposit} has no selected atoms for required author positions '
				f'{feature}. Review the deposit and the builder selection.')

	def require_chains(self, chains: collections.abc.Iterable[str]) -> None:
		"""Require selected polymer atoms for each highlighted author chain."""
		author_chains = self.atoms.get('_atom_site.auth_asym_id', ())
		label_positions = self.atoms.get('_atom_site.label_seq_id', ())
		present = {chain for chain, position in zip(author_chains, label_positions)
			if position not in MISSING_CIF_VALUES}
		missing = sorted(set(chains) - present)
		if missing:
			feature = ', '.join(missing)
			raise ValueError(f'{self.deposit} has no selected polymer atoms for required author chains '
				f'{feature}. Review the deposit and the builder selection.')

	def _matching_rows(self, chain: str | None, element: str | None) -> collections.abc.Iterator[int]:
		"""Yield selected row indices satisfying the requested author chain and element."""
		chains = self.atoms.get('_atom_site.auth_asym_id')
		elements = self.atoms.get('_atom_site.type_symbol')
		if element is not None:
			element = element.upper()
		for i in range(len(self.xyz)):
			if chain is not None and (chains is None or chains[i] != chain):
				continue
			if element is not None and (elements is None or elements[i].upper() != element):
				continue
			yield i

	def _author_number(self, index: int) -> int | None:
		"""Read a numeric author residue position when the deposit provides one."""
		numbers = self.atoms.get('_atom_site.auth_seq_id')
		if numbers is None or not re.fullmatch(r'[+-]?[0-9]+', numbers[index]):
			return None
		number = int(numbers[index])
		return number


@dataclasses.dataclass(frozen=True)
class Clip:
	"""A classroom clip's deposit accession and distinct output directory."""
	code: str
	name: str | None = dataclasses.field(default=None, kw_only=True)
	direct: bool = dataclasses.field(default=False, kw_only=True)

	def __post_init__(self) -> None:
		if not re.fullmatch(r'[0-9][A-Z0-9]{3}', self.code):
			raise ValueError(f'Expected a PDB accession for the clip, got {self.code!r}')
		if self.name is not None and not re.fullmatch(r'[A-Za-z0-9_-]+', self.name):
			raise ValueError(f'Expected a clip name using letters, numbers, underscores or hyphens, '
				f'got {self.name!r}')

	@property
	def output_directory(self) -> pathlib.Path:
		"""Locate the build output without reading the deposit or creating directories."""
		group = 'quaternary' if self.direct else 'showcase'
		directory = self.code if self.name is None else f'{self.code}_{self.name}'
		return ROOT / 'output' / group / directory

	def load(self, omit: tuple[str, ...] = ('HOH',), chain: str | None = None) -> Structure:
		"""Select model-1 rows in memory for the builder's geometry and site checks.

		Direct rendering uses the deposit with its residue omission rules. Filtered builds
		exclude zero-occupancy rows and prepare the selection in deposit order at render time.
		"""
		if self.direct and chain is not None:
			raise ValueError('Chain selection requires a filtered input')
		deposit = _source_path(self.code)
		deposit_sha256 = native.sha256(deposit)
		data, coordinates = inputs.read_cif(deposit, self.code)
		if native.sha256(deposit) != deposit_sha256:
			raise ValueError(f'Deposit changed during selection: {deposit}. Repeat with a stable file.')
		out = self.output_directory
		labels = data['_atom_site.label_comp_id']
		authors = data.get('_atom_site.auth_comp_id', labels)
		models = data.get('_atom_site.pdbx_PDB_model_num', ['1'] * len(labels))
		columns = {key.lower(): values for key, values in data.items()}
		missing = ['.'] * len(labels)
		occupancies = columns.get('_atom_site.occupancy', missing)
		label_alts = columns.get('_atom_site.label_alt_id', missing)
		author_alts = columns.get('_atom_site.auth_alt_id', missing)
		chains = data.get('_atom_site.auth_asym_id')
		keep = []
		for i, model in enumerate(models):
			model_number = 1 if model in MISSING_CIF_VALUES else int(model)
			if model_number != RENDER_MODEL:
				continue
			name = authors[i] if self.direct and authors[i] not in MISSING_CIF_VALUES else labels[i]
			if name in omit:
				continue
			if chain is not None and (chains is None or chains[i] != chain):
				continue
			occupancy = occupancies[i]
			if occupancy not in MISSING_CIF_VALUES:
				try:
					value = float(occupancy)
				except ValueError as error:
					raise ValueError(f'{deposit} atom_site row {i + 1} has invalid occupancy '
						f'{occupancy!r}. Review the deposit and builder selection.') from error
				if not math.isfinite(value) or value < 0:
					raise ValueError(f'{deposit} atom_site row {i + 1} has invalid occupancy '
						f'{occupancy!r}. Review the deposit and builder selection.')
				if value == 0:
					if self.direct:
						raise ValueError(f'{deposit} has a zero-occupancy atom in model {RENDER_MODEL} '
							f'at atom_site row {i + 1}. Review the selection or use a filtered clip.')
					continue
			alternate = label_alts[i] if label_alts[i] not in MISSING_CIF_VALUES else author_alts[i]
			if alternate not in MISSING_CIF_VALUES and alternate.strip():
				raise ValueError(f'{deposit} has alternate conformers in the selection '
					f'at atom_site row {i + 1}. Review the native conformer selection before rendering.')
			keep.append(i)
		if not keep:
			raise ValueError(f'No atoms selected from {self.code}')
		atoms = {key: [values[i] for i in keep] for key, values in data.items()
			if key.startswith('_atom_site.')}
		xyz = coordinates[keep]
		source = deposit if self.direct else out / 'selected.cif'
		return Structure(source, out, xyz, atoms, deposit, deposit_sha256, omit if self.direct else ())


#============================================
def _source_path(code: str) -> pathlib.Path:
	if code not in inputs.showcase_ids(ROOT):
		raise ValueError(f'Unknown input {code}')
	source = ROOT / 'output/inputs' / f'{code}.cif'
	if not source.is_file():
		raise FileNotFoundError(f'Missing {source}. Run bash examples/showcase/download_inputs.sh')
	return source


#============================================
def original(code: str) -> pathlib.Path:
	"""Locate a supported local deposit and check its accession."""
	source = _source_path(code)
	inputs.check_identity(source, code)
	return source


