"""Validate the deposited GroEL assembly for both rotation builders."""

import collections
import pathlib

import Bio.PDB.MMCIF2Dict
import numpy


def input_coordinates(filename: pathlib.Path) -> tuple[numpy.ndarray, dict]:
	"""Check this deposited assembly, without interpreting assembly operators again."""
	data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(filename))
	groups = data['_atom_site.group_PDB']
	keep = [i for i, group in enumerate(groups) if group == 'ATOM']
	chains = collections.Counter(data['_atom_site.auth_asym_id'][i] for i in keep)
	expected = {chain: 3847 for base in 'ABCDEFG' for chain in (base, f'{base}-2')}
	if dict(chains) != expected or len(keep) != 53858:
		raise ValueError(f'Expected complete fourteen-chain GroEL assembly: {chains}')
	omitted = [data['_atom_site.label_comp_id'][i]
		for i, group in enumerate(groups) if group != 'ATOM']
	if collections.Counter(omitted) != {'HOH': 298}:
		raise ValueError('Expected only the 298 deposited waters outside the protein')
	if {data['_atom_site.label_alt_id'][i] for i in keep} != {'.'}:
		raise ValueError('Unexpected alternate conformers; inspect native selection before rendering')
	coordinates = numpy.array([[float(data[f'_atom_site.Cartn_{axis}'][i])
		for axis in 'xyz'] for i in keep])
	if not numpy.isfinite(coordinates).all():
		raise ValueError('Non-finite input coordinates')
	counts = {'protein_atoms': len(keep), 'chains': dict(chains), 'omitted_waters': 298}
	return coordinates, counts
