"""Check the reviewed inputs and verify the exact native coordinate handoff."""

import pathlib

import Bio.PDB
import Bio.PDB.MMCIF2Dict
import numpy

import protein_animator.native as native

ROOT = native.ROOT
HERE = ROOT / 'examples/showcase'


def original(code: str) -> pathlib.Path:
	for line in (HERE / 'inputs.sha256').read_text().splitlines():
		digest, filename = line.split()
		source = ROOT / filename
		if source.stem == code:
			if native.sha256(source) != digest:
				raise ValueError(f'Review changed input {source}')
			return source
	raise ValueError(f'Unknown input {code}')


def load(code: str, omit: tuple[str, ...] = ('HOH',), chain: str | None = None,
	direct: bool = False) -> tuple[pathlib.Path, pathlib.Path, numpy.ndarray, dict]:
	"""Keep positive-occupancy rows, preserving modified residues and atom order."""
	source = original(code)
	out = ROOT / 'output' / ('quaternary' if direct else 'showcase') / code
	out.mkdir(parents=True, exist_ok=True)
	target = out / 'selected.cif'
	data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(source))
	keep = []
	for i, name in enumerate(data['_atom_site.label_comp_id']):
		if name in omit or float(data['_atom_site.occupancy'][i]) == 0:
			continue
		if chain is not None and data['_atom_site.auth_asym_id'][i] != chain:
			continue
		keep.append(i)
	atoms = {key: [values[i] for i in keep] for key, values in data.items()
		if key.startswith('_atom_site.')}
	xyz = numpy.array([atoms[f'_atom_site.Cartn_{a}'] for a in 'xyz'], dtype=float).T
	if not numpy.isfinite(xyz).all():
		raise ValueError(f'Non-finite coordinates in {code}')
	if direct:
		return source, out, xyz, atoms
	writer = Bio.PDB.MMCIFIO()
	writer.set_dict({'data_': source.stem, **atoms})
	writer.save(str(target))
	readback = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(target))
	if any(readback[key] != values for key, values in atoms.items()):
		raise ValueError(f'Atom handoff changed for {source}')
	return target, out, xyz, readback
