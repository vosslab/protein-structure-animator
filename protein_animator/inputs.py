"""Resolve and download structural inputs while preserving deposited bytes."""

import argparse
import io
import itertools
import pathlib
import random
import re
import subprocess
import tempfile
import time

import Bio.PDB.MMCIF2Dict
import numpy

import protein_animator.native as native


#============================================
def showcase_ids(root: pathlib.Path) -> list[str]:
	"""Read the accession inventory for the classroom builders."""
	inventory = root / 'examples/showcase/inputs.txt'
	codes = inventory.read_text().splitlines()
	valid_codes = all(re.fullmatch(r'[0-9][A-Z0-9]{3}', code) for code in codes)
	if not codes or not valid_codes or len(codes) != len(set(codes)):
		raise ValueError(f'Expected one unique PDB ID per line in {inventory}')
	return codes


#============================================
def _read_cif(path: pathlib.Path) -> dict:
	try:
		return Bio.PDB.MMCIF2Dict.MMCIF2Dict(str(path))
	except (ValueError, IndexError) as error:
		raise ValueError(f'Malformed mmCIF in {path}: {error}') from error


#============================================
def _check_identity(data: dict, path: pathlib.Path, code: str, assembly: bool = False) -> None:
	block = data.get('data_', '').upper()
	entry_ids = [entry.upper() for entry in data.get('_entry.id', [])]
	# RCSB's assembly coordinates can omit the accession by using XXXX in both fields.
	allowed = {code, 'XXXX'} if assembly else {code}
	if block not in allowed or entry_ids != [block]:
		raise ValueError(f'Expected PDB {code} in {path}. Found data block {block!r}, entry {entry_ids}')


#============================================
def check_identity(path: pathlib.Path, code: str) -> None:
	"""Verify a deposited entry without parsing the atom table on the usual RCSB layout."""
	with path.open() as handle:
		header = ''.join(itertools.islice(handle, 3))
	try:
		data = Bio.PDB.MMCIF2Dict.MMCIF2Dict(io.StringIO(header))
	except (ValueError, IndexError):
		data = {}
	if '_entry.id' not in data:
		# CIF permits comments and categories before the entry ID.
		data = _read_cif(path)
	_check_identity(data, path, code)


#============================================
def read_cif(path: pathlib.Path, code: str, assembly: bool = False) -> tuple[dict, numpy.ndarray]:
	"""Read the identified mmCIF and require a nonempty table of finite Cartesian positions."""
	data = _read_cif(path)
	_check_identity(data, path, code, assembly)
	columns = [data.get(f'_atom_site.Cartn_{axis}', []) for axis in 'xyz']
	count = len(columns[0])
	atom_data = [values for key, values in data.items() if key.startswith('_atom_site.')]
	if not all(columns) or any(len(values) != count for values in atom_data):
		raise ValueError(f'Missing or incomplete atom coordinates in {path}')
	try:
		coordinates = numpy.array(columns, dtype=float).T
	except ValueError as error:
		raise ValueError(f'Malformed atom coordinates in {path}: {error}') from error
	if not numpy.isfinite(coordinates).all():
		raise ValueError(f'Non-finite atom coordinates in {path}')
	return data, coordinates


#============================================
def _read_download(path: pathlib.Path, code: str,
		companion_chains: set[tuple[str, str]] | None) -> dict:
	"""Check whether an anonymous assembly remaps the expected deposited polymer chains."""
	data, _ = read_cif(path, code, assembly=companion_chains is not None)
	if companion_chains is not None and data['data_'].upper() == 'XXXX':
		polymer_entities = set(data.get('_entity_poly.entity_id', []))
		remapped_entities = data.get('_pdbx_chain_remapping.entity_id', [])
		original_chains = data.get('_pdbx_chain_remapping.orig_auth_asym_id', [])
		assembly_chains = {
			(entity, chain)
			for entity, chain in zip(remapped_entities, original_chains, strict=True)
			if entity in polymer_entities
		}
		if not companion_chains or assembly_chains != companion_chains:
			raise ValueError(f'Anonymous assembly {path} does not match the deposited polymer chains '
				f'of PDB {code}')
	return data


#============================================
def _download(target: pathlib.Path, code: str, url: str,
		companion_chains: set[tuple[str, str]] | None) -> dict:
	"""Validate a temporary download before installing it at its final name."""
	with tempfile.TemporaryDirectory(dir=target.parent, prefix=f'.{target.stem}-') as directory:
		candidate = pathlib.Path(directory) / target.name
		time.sleep(random.random())
		subprocess.run(['curl', '--fail', '--silent', '--show-error', '--location',
			'--proto', '=https', '--proto-redir', '=https', '--connect-timeout', '15',
			'--max-time', '120', url, '-o', str(candidate)], check=True)
		data = _read_download(candidate, code, companion_chains)
		# A downloader that finishes concurrently may already have installed the file.
		try:
			target.hardlink_to(candidate)
		except FileExistsError:
			return _read_download(target, code, companion_chains)
	return data


#============================================
def download(root: pathlib.Path, group: str) -> None:
	"""Retrieve missing entries and validate the retained local files."""
	assembly_codes: tuple[str, ...] = ()
	if group == 'showcase':
		files = [(code, f'{code}.cif', f'{code}.cif', False) for code in showcase_ids(root)]
	elif group == 'examples':
		assembly_codes = ('1OEL', '8DBU')
		files = [(code, f'{code}.cif', f'{code.lower()}.cif', False)
			for code in ('3O80', '3O8M', '3N0G') + assembly_codes]
		files += [(code, f'{code}-assembly1.cif', f'{code.lower()}_assembly1.cif', True)
			for code in assembly_codes]
	else:
		raise ValueError(f'Unknown input group {group}')
	target_directory = root / 'output/inputs'
	target_directory.mkdir(parents=True, exist_ok=True)
	deposited_chains = {}
	for code, remote_name, local_name, assembly in files:
		target = target_directory / local_name
		companion_chains = deposited_chains[code] if assembly else None
		if target.exists():
			data = _read_download(target, code, companion_chains)
		else:
			print(f'Downloading {remote_name} to {target}')
			data = _download(target, code, f'https://files.rcsb.org/download/{remote_name}',
				companion_chains)
		if not assembly and code in assembly_codes:
			deposited_chains[code] = {
				(entity, chain.strip())
				for entity, chains in zip(data.get('_entity_poly.entity_id', []),
					data.get('_entity_poly.pdbx_strand_id', []), strict=True)
				for chain in chains.split(',')
			}


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('group', choices=('showcase', 'examples'))
	args = parser.parse_args()
	try:
		download(native.ROOT, args.group)
	except (OSError, ValueError, subprocess.CalledProcessError) as error:
		raise SystemExit(str(error)) from error


if __name__ == '__main__':
	main()
