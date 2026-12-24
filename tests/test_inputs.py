"""Protect accession-based validation and retention of local structural inputs."""

# Standard Library
import pathlib
import unittest.mock

# PIP3 modules
import pytest

# local repo modules
import protein_animator.inputs as inputs


#============================================
def cif_text(accession: str, x: str) -> str:
	"""Build a small mmCIF with one atom and a configurable X coordinate."""
	text = f'data_{accession}\n#\n_entry.id {accession}\n#\n'
	text += 'loop_\n_atom_site.id\n'
	text += '_atom_site.Cartn_x\n_atom_site.Cartn_y\n_atom_site.Cartn_z\n'
	text += f'1 {x} 2.5 -3.0\n#\n'
	return text


#============================================
@pytest.mark.parametrize('x', [1.25, 2.75], ids=['original', 'revised'])
def test_showcase_keeps_valid_local_revision(tmp_path: pathlib.Path, x: float) -> None:
	"""Keep valid cached deposits available when their coordinates change."""
	inventory = tmp_path / 'examples/showcase/inputs.txt'
	inventory.parent.mkdir(parents=True)
	inventory.write_text('9ZZZ\n')
	target = tmp_path / 'output/inputs/9ZZZ.cif'
	target.parent.mkdir(parents=True)
	original = cif_text('9ZZZ', str(x))
	target.write_text(original)

	with unittest.mock.patch('subprocess.run', side_effect=AssertionError('Unexpected download')):
		inputs.download(tmp_path, 'showcase')

	_, coordinates = inputs.read_cif(target, '9ZZZ')
	assert coordinates.tolist() == [[x, 2.5, -3.0]]
	assert target.read_text() == original


#============================================
@pytest.mark.parametrize('accession, x', [
	pytest.param('9ZZY', '1.25', id='wrong-accession'),
	pytest.param('XXXX', '1.25', id='anonymous-assembly'),
	pytest.param('9ZZZ', '?', id='missing-coordinate'),
	pytest.param('9ZZZ', 'nan', id='non-finite-coordinate'),
])
def test_read_cif_rejects_invalid_input(tmp_path: pathlib.Path, accession: str, x: str) -> None:
	"""Reject a different entry and coordinates that cannot locate an atom."""
	target = tmp_path / '9ZZZ.cif'
	target.write_text(cif_text(accession, x))

	with pytest.raises(ValueError):
		inputs.read_cif(target, '9ZZZ')


#============================================
def test_examples_rejects_swap_between_anonymous_assemblies(tmp_path: pathlib.Path) -> None:
	"""Only retain an anonymous assembly whose original chains match its accessioned deposit."""
	directory = tmp_path / 'output/inputs'
	directory.mkdir(parents=True)
	for code in ('3O80', '3O8M', '3N0G'):
		(directory / f'{code.lower()}.cif').write_text(cif_text(code, '1.25'))
	for code, chain in (('1OEL', 'A'), ('8DBU', 'B')):
		deposit = cif_text(code, '1.25')
		deposit += f'_entity_poly.entity_id 1\n_entity_poly.pdbx_strand_id {chain}\n'
		(directory / f'{code.lower()}.cif').write_text(deposit)
		assembly = cif_text('XXXX', '2.75')
		assembly += '_entity_poly.entity_id 1\n'
		assembly += '_pdbx_chain_remapping.entity_id 1\n'
		assembly += f'_pdbx_chain_remapping.orig_auth_asym_id {chain}\n'
		(directory / f'{code.lower()}_assembly1.cif').write_text(assembly)

	with unittest.mock.patch('subprocess.run', side_effect=AssertionError('Unexpected download')):
		inputs.download(tmp_path, 'examples')
		groel = directory / '1oel_assembly1.cif'
		companion = directory / '1oel.cif'
		_, coordinates = inputs.read_assembly(groel, '1OEL', companion)
		assert coordinates.tolist() == [[2.75, 2.5, -3.0]]
		atp_synthase = directory / '8dbu_assembly1.cif'
		groel.write_bytes(atp_synthase.read_bytes())
		with pytest.raises(ValueError, match='deposited polymer chains of PDB 1OEL'):
			inputs.read_assembly(groel, '1OEL', companion)
		with pytest.raises(ValueError, match='deposited polymer chains of PDB 1OEL'):
			inputs.download(tmp_path, 'examples')
