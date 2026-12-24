"""Protect capsid assembly coordinates and lattice classification."""

# Standard Library
import pathlib
import unittest.mock

# PIP3 modules
import numpy
import pytest
import Bio.PDB.MMCIF2Dict
import scipy.spatial.transform

# Local repo modules
import protein_animator.capsids as capsids
import protein_animator.structures as structures
import protein_animator.capsid_shell as capsid_shell


#============================================
def test_load_frames_shell_about_displaced_assembly_center() -> None:
	"""Use the affine assembly center and exclude a distant CA from model 2."""
	center = numpy.array([11.0, -7.0, 19.0])
	rotations = scipy.spatial.transform.Rotation.create_group('I').as_matrix()
	translations = center - rotations @ center
	data = {
		'_pdbx_struct_assembly_gen.assembly_id': ['1'],
		'_pdbx_struct_assembly_gen.oper_expression': ['(1-60)'],
		'_pdbx_struct_assembly_gen.asym_id_list': ['A'],
		'_pdbx_struct_oper_list.id': [str(index) for index in range(1, len(rotations) + 1)],
		'_entity_poly.entity_id': ['1'],
		'_atom_site.label_asym_id': ['A', 'A', 'A'],
		'_atom_site.label_entity_id': ['1', '1', '1'],
		'_atom_site.pdbx_PDB_model_num': ['1', '1', '2'],
		'_atom_site.auth_atom_id': ['CA', 'CA', 'CA'],
		'_atom_site.label_atom_id': ['CA', 'CA', 'CA'],
		'_atom_site.label_alt_id': ['.', '.', '.'],
		'_atom_site.occupancy': ['1', '1', '1'],
		'_atom_site.Cartn_x': ['14', '11', '200'],
		'_atom_site.Cartn_y': ['-3', '-7', '0'],
		'_atom_site.Cartn_z': ['19', '21', '0'],
	}
	prefix = '_pdbx_struct_oper_list.'
	for row in range(3):
		data[f'{prefix}vector[{row + 1}]'] = list(map(str, translations[:, row]))
		for column in range(3):
			field = f'{prefix}matrix[{row + 1}][{column + 1}]'
			data[field] = list(map(str, rotations[:, row, column]))

	with (unittest.mock.patch.object(structures, 'original', return_value=pathlib.Path('shell.cif')),
		unittest.mock.patch.object(Bio.PDB.MMCIF2Dict, 'MMCIF2Dict', return_value=data)):
		shell = capsid_shell.load('shell', 'A')

	assert shell.center == pytest.approx(center)
	assert shell.radius == pytest.approx(5.0)
	assert shell.counts == {'A': 2}
	copy_center = rotations[1] @ [12.5, -5.0, 20.0] + translations[1]
	assert shell.copy_centers['A', 2] == pytest.approx(copy_center)


#============================================
def test_equal_triangulation_numbers_allow_different_lattice_classes() -> None:
	"""Ordered lattice steps determine class when T alone is ambiguous."""
	straight = capsids.Capsid('test', 'Straight', file_label='Straight', h=7, k=0,
		colors={'A': 'ABCDEF'}, prompt='Find a vertex.')
	skew = capsids.Capsid('test', 'Skew', file_label='Skew', h=5, k=3, hand='left',
		colors={'A': 'ABCDEF'}, prompt='Find a vertex.')

	assert straight.t == skew.t == 49
	assert (straight.lattice_class, skew.lattice_class) == ('I', 'III')


#============================================
@pytest.mark.parametrize(('pseudo', 'expected'), [
	(False, 'capsids/T03_Coat_TEST'),
	(True, 'capsids/pT03_Coat_TEST'),
])
def test_media_path_uses_number_and_file_label(pseudo: bool, expected: str) -> None:
	"""Use the lattice number and short file label for ordinary and pseudo coats."""
	capsid = capsids.Capsid('TEST', 'The coat display name', file_label='Coat', h=1, k=1,
		colors={'A': 'ABCDEF'}, prompt='Find a vertex.', pseudo=pseudo)

	assert capsid.media_path == pathlib.Path(expected)
