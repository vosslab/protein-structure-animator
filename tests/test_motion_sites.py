"""Protect polymer C-alpha selection and motion-frame identity preservation."""

import pathlib

import numpy

import protein_animator.motion_sites as motion_sites


#============================================
def test_read_retains_modified_polymer_residues_and_round_trips_them(
		tmp_path: pathlib.Path) -> None:
	"""A polymer HETATM C-alpha survives selection, subsetting, and frame output.

	A failure means native motion would omit a modified protein residue. Restore
	polymer-entity selection without making the accepted residue names a fixed list.
	"""
	source = tmp_path / 'sites.cif'
	source.write_text("""data_sites
loop_
_entity_poly.entity_id
1
loop_
_atom_site.group_PDB
_atom_site.id
_atom_site.type_symbol
_atom_site.label_atom_id
_atom_site.label_comp_id
_atom_site.label_asym_id
_atom_site.label_entity_id
_atom_site.label_seq_id
_atom_site.label_alt_id
_atom_site.pdbx_PDB_ins_code
_atom_site.Cartn_x
_atom_site.Cartn_y
_atom_site.Cartn_z
_atom_site.occupancy
_atom_site.pdbx_PDB_model_num
_atom_site.auth_asym_id
_atom_site.auth_comp_id
_atom_site.auth_seq_id
ATOM 1 C CA GLY A 1 1 . ? 1.0 2.0 3.0 1.00 1 A GLY 10
HETATM 2 C CA PTR A 1 2 . ? 4.0 5.0 6.0 1.00 1 A PTR 11
HETATM 3 CA CA CA B 2 . . ? 7.0 8.0 9.0 1.00 1 A CA 12
ATOM 4 C CA PHE A 1 3 A ? 10.0 11.0 12.0 0.50 1 A PHE 13
ATOM 5 C CA SER A 1 4 . ? 13.0 14.0 15.0 0.00 1 A SER 14
HETATM 6 C CA PTR A 1 2 . ? 16.0 17.0 18.0 1.00 2 A PTR 11
ATOM 7 C CA PHE A 1 3 B ? 20.0 21.0 22.0 0.50 1 A PHE 13
""")

	sites = motion_sites.read(source, ('A',))
	assert sites.keys == (
		('A', 10, '', 'GLY'), ('A', 11, '', 'PTR'), ('A', 13, '', 'PHE'))
	assert numpy.allclose(sites.xyz[2], numpy.array([10.0, 11.0, 12.0]))
	assert sites._atoms['_atom_site.group_PDB'][1] == 'HETATM'
	subset = sites.subset((sites.keys[2], sites.keys[0], sites.keys[1]))
	target = tmp_path / 'motion.cif'
	subset.write(target, subset.xyz + numpy.array([1.0, 0.0, 0.0]))
	round_tripped = motion_sites.read(target, ('A',))

	assert round_tripped.keys == subset.keys
	assert round_tripped._atoms['_atom_site.group_PDB'][2] == 'HETATM'
	assert round_tripped._atoms['_atom_site.label_comp_id'][2] == 'PTR'
	assert numpy.allclose(round_tripped.xyz, subset.xyz + numpy.array([1.0, 0.0, 0.0]))


#============================================
def test_matched_keys_uses_author_chain_and_polymer_labels() -> None:
	"""Shared label positions retain each deposit's distinct author identities."""
	reference = motion_sites.Sites(
		(
			('A', 1, '', 'GLY'), ('A', 2, 'A', 'SER'), ('A', 3, '', 'THR'),
			('A', 4, '', 'VAL'), ('A', 5, '', 'ASP'),
		),
		numpy.zeros((5, 3)),
		{
			'_atom_site.label_seq_id': ('1', '2', '3', '4', '5'),
			'_atom_site.label_comp_id': ('GLY', 'SER', 'THR', 'VAL', 'ASP'),
		},
	)
	other = motion_sites.Sites(
		(
			('A', 1003, '', 'THR'), ('A', 1001, '', 'GLY'), ('A', 1004, '', 'ILE'),
			('A', 1002, 'B', 'SER'),
		),
		numpy.zeros((4, 3)),
		{
			'_atom_site.label_seq_id': ('3', '1', '4', '2'),
			'_atom_site.label_comp_id': ('THR', 'GLY', 'ILE', 'SER'),
		},
	)

	matched_reference, matched_other = reference.matched_keys(other)

	assert matched_reference == (
		('A', 1, '', 'GLY'), ('A', 2, 'A', 'SER'), ('A', 3, '', 'THR'))
	assert matched_other == (
		('A', 1001, '', 'GLY'), ('A', 1002, 'B', 'SER'), ('A', 1003, '', 'THR'))
