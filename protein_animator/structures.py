"""Check the reviewed inputs and verify the exact native coordinate handoff."""

import re
import pathlib
import tempfile
import dataclasses

import Bio.PDB
import Bio.PDB.MMCIF2Dict
import numpy

import protein_animator.inputs as inputs
import protein_animator.native as native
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

		delivery.invalidate_render(self.out)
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
			candidate.replace(self.source)
		return source_sha256

	def require_component(self, name: str, *, number: int | None = None,
		element: str | None = None) -> numpy.ndarray:
		"""Return selected coordinates by native residue name and optional author number or element."""
		label_names = self.atoms['_atom_site.label_comp_id']
		author_names = self.atoms.get('_atom_site.auth_comp_id', label_names)
		author_numbers = self.atoms.get('_atom_site.auth_seq_id')
		selected = []
		for i, author_name in enumerate(author_names):
			component = label_names[i] if author_name in MISSING_CIF_VALUES else author_name
			if component != name or component in self.omissions:
				continue
			if number is not None:
				author_number = author_numbers[i] if author_numbers is not None else ''
				if not re.fullmatch(r'[+-]?[0-9]+', author_number) or int(author_number) != number:
					continue
			if element is None or self.atoms['_atom_site.type_symbol'][i].upper() == element.upper():
				selected.append(i)
		if selected:
			coordinates = self.xyz[selected]
			return coordinates
		feature = name if number is None else f'{name} {number}'
		if element is not None:
			feature += f' with element {element}'
		raise ValueError(f'{self.deposit} has no selected atoms for required component {feature}. '
			'Review the deposit and the builder selection.')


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


#============================================
def output_directory(code: str, *, direct: bool = False) -> pathlib.Path:
	"""Locate the build output without reading the deposit or creating directories."""
	directory = ROOT / 'output' / ('quaternary' if direct else 'showcase') / code
	return directory


#============================================
def load(code: str, omit: tuple[str, ...] = ('HOH',), chain: str | None = None,
	direct: bool = False) -> Structure:
	"""Select model-1 rows in memory for the builder's geometry and site checks.

	Direct rendering uses the deposit with its residue omission rules. Filtered builds
	prepare the selected rows in their original order at render time.
	"""
	if direct and chain is not None:
		raise ValueError('Chain selection requires a filtered input')
	deposit = _source_path(code)
	deposit_sha256 = native.sha256(deposit)
	data, coordinates = inputs.read_cif(deposit, code)
	if native.sha256(deposit) != deposit_sha256:
		raise ValueError(f'Deposit changed during selection: {deposit}. Repeat with a stable file.')
	out = output_directory(code, direct=direct)
	labels = data['_atom_site.label_comp_id']
	authors = data.get('_atom_site.auth_comp_id', labels)
	models = data.get('_atom_site.pdbx_PDB_model_num', ['1'] * len(labels))
	occupancies = data.get('_atom_site.occupancy', ['1'] * len(labels))
	keep = []
	for i, model in enumerate(models):
		model_number = 1 if model in MISSING_CIF_VALUES else int(model)
		if model_number != RENDER_MODEL:
			continue
		name = authors[i] if direct and authors[i] not in MISSING_CIF_VALUES else labels[i]
		occupancy = occupancies[i]
		if name in omit or (occupancy not in MISSING_CIF_VALUES and float(occupancy) == 0):
			continue
		if chain is not None and data['_atom_site.auth_asym_id'][i] != chain:
			continue
		keep.append(i)
	if not keep:
		raise ValueError(f'No atoms selected from {code}')
	atoms = {key: [values[i] for i in keep] for key, values in data.items()
		if key.startswith('_atom_site.')}
	xyz = coordinates[keep]
	source = deposit if direct else out / 'selected.cif'
	return Structure(source, out, xyz, atoms, deposit, deposit_sha256, omit if direct else ())
