"""Check the reviewed inputs and verify the exact native coordinate handoff."""

import re
import pathlib
import dataclasses

import Bio.PDB
import Bio.PDB.MMCIF2Dict
import numpy

import protein_animator.inputs as inputs
import protein_animator.native as native

ROOT = native.ROOT


@dataclasses.dataclass(frozen=True, eq=False)
class Structure:
	"""The deposit revision, native input and selected atom rows in deposit order."""
	source: pathlib.Path
	out: pathlib.Path
	xyz: numpy.ndarray
	atoms: dict
	deposit: pathlib.Path
	deposit_sha256: str
	omissions: tuple[str, ...] = ()

	def require_component(self, name: str, *, number: int | None = None,
		element: str | None = None) -> numpy.ndarray:
		"""Return selected coordinates by native residue name and optional author number or element."""
		label_names = self.atoms['_atom_site.label_comp_id']
		author_names = self.atoms.get('_atom_site.auth_comp_id', label_names)
		author_numbers = self.atoms.get('_atom_site.auth_seq_id')
		selected = []
		for i, author_name in enumerate(author_names):
			component = label_names[i] if author_name in ('', '.', '?') else author_name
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
	"""Select positive-occupancy rows and prepare the native input.

	Direct rendering uses the deposit with its residue omission rules. Other builds
	write the selected rows in their original order to a filtered mmCIF.
	"""
	if direct and chain is not None:
		raise ValueError('Chain selection requires a filtered input')
	deposit = _source_path(code)
	deposit_sha256 = native.sha256(deposit)
	data, coordinates = inputs.read_cif(deposit, code)
	if not direct and native.sha256(deposit) != deposit_sha256:
		raise ValueError(f'Deposit changed during selection: {deposit}. Repeat with a stable file.')
	out = output_directory(code, direct=direct)
	out.mkdir(parents=True, exist_ok=True)
	target = out / 'selected.cif'
	keep = []
	for i, name in enumerate(data['_atom_site.label_comp_id']):
		if name in omit or float(data['_atom_site.occupancy'][i]) == 0:
			continue
		if chain is not None and data['_atom_site.auth_asym_id'][i] != chain:
			continue
		keep.append(i)
	if not keep:
		raise ValueError(f'No atoms selected from {code}')
	atoms = {key: [values[i] for i in keep] for key, values in data.items()
		if key.startswith('_atom_site.')}
	xyz = coordinates[keep]
	if direct:
		return Structure(deposit, out, xyz, atoms, deposit, deposit_sha256, omit)
	writer = Bio.PDB.MMCIFIO()
	writer.set_dict({'data_': deposit.stem, **atoms})
	writer.save(str(target))
	readback = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(target))
	if any(readback[key] != values for key, values in atoms.items()):
		raise ValueError(f'Atom handoff changed for {deposit}')
	return Structure(target, out, xyz, readback, deposit, deposit_sha256)
