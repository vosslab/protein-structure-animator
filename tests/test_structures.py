"""Protect completed classroom renders from incompatible deposit revisions."""

import pathlib
import unittest.mock

import pytest

import builders.build_trypsin as build_trypsin
import protein_animator.views as views
import protein_animator.native as native
import protein_animator.delivery as delivery
import protein_animator.structures as structures


#============================================
@pytest.mark.parametrize('revised_rows, model_tag, missing_feature', [
	pytest.param('3 ATOM C GLY A 1 7 8 9 1 1\n', 'pdbx_PDB_model_num',
		'required component BEN', id='removed-ligand'),
	pytest.param('2 HETATM C BEN A . 4 5 6 1 2\n3 ATOM C GLY A 1 7 8 9 1 1\n',
		'pdbx_PDB_model_num', 'required component BEN', id='model-two-only'),
	pytest.param('2 HETATM C BEN A . 4 5 6 1 2\n3 ATOM C GLY A 1 7 8 9 1 1\n',
		'pdbx_pdb_model_num', 'required component BEN', id='lowercase-model-tag'),
	pytest.param('2 HETATM C BEN A . 4 5 6 1 1\n', 'pdbx_PDB_model_num',
		'required author chains A', id='ligands-without-polymer'),
])
def test_trypsin_preflight_preserves_completed_render(tmp_path: pathlib.Path,
	monkeypatch: pytest.MonkeyPatch, revised_rows: str, model_tag: str, missing_feature: str) -> None:
	"""Reject a revision missing a selected teaching feature before changing prior outputs."""
	inventory = tmp_path / 'examples/showcase/inputs.txt'
	inventory.parent.mkdir(parents=True)
	inventory.write_text('3PTB\n')
	deposit = tmp_path / 'output/inputs/3PTB.cif'
	deposit.parent.mkdir(parents=True)
	header_and_calcium = f'''data_3PTB
_entry.id 3PTB
loop_
_atom_site.id
_atom_site.group_PDB
_atom_site.type_symbol
_atom_site.label_comp_id
_atom_site.auth_asym_id
_atom_site.label_seq_id
_atom_site.Cartn_x
_atom_site.Cartn_y
_atom_site.Cartn_z
_atom_site.occupancy
_atom_site.{model_tag}
1 HETATM CA CA A . 1 2 3 1 1
'''
	deposit.write_text(header_and_calcium
		+ '2 HETATM C BEN A . 4 5 6 1 1\n3 ATOM C GLY A 1 7 8 9 1 1\n')
	monkeypatch.setattr(structures, 'ROOT', tmp_path)
	with unittest.mock.patch.object(views, 'render_framed_views') as render:
		build_trypsin.build(tmp_path / 'unused_illustrate')
		render.assert_called_once()
	out = build_trypsin.CLIP.output_directory
	selected = out / 'selected.cif'
	delivery.publish_render(out, {'source': native.sha256(selected)})
	record = out / 'render.json'
	completed = selected.read_bytes(), record.read_bytes()

	deposit.write_text(header_and_calcium + revised_rows)
	with unittest.mock.patch.object(views, 'render_framed_views') as render:
		with pytest.raises(ValueError, match=missing_feature):
			build_trypsin.build(tmp_path / 'unused_illustrate')
		render.assert_not_called()
	assert (selected.read_bytes(), record.read_bytes()) == completed


#============================================
def test_clips_can_share_a_deposit_with_different_author_selections(tmp_path: pathlib.Path,
	monkeypatch: pytest.MonkeyPatch) -> None:
	"""A second clip can filter the same deposit without replacing the first build."""
	whole = structures.Clip('3PTB')
	pocket = structures.Clip('3PTB', name='pocket')
	inventory = tmp_path / 'examples/showcase/inputs.txt'
	inventory.parent.mkdir(parents=True)
	inventory.write_text('3PTB\n')
	deposit = tmp_path / 'output/inputs/3PTB.cif'
	deposit.parent.mkdir(parents=True)
	deposit.write_text('''data_3PTB
_entry.id 3PTB
loop_
_atom_site.id
_atom_site.group_PDB
_atom_site.type_symbol
_atom_site.label_atom_id
_atom_site.label_comp_id
_atom_site.label_asym_id
_atom_site.label_seq_id
_atom_site.auth_asym_id
_atom_site.auth_seq_id
_atom_site.Cartn_x
_atom_site.Cartn_y
_atom_site.Cartn_z
1 ATOM N N GLY X 1 A 35 1 2 3
2 ATOM C CA GLY Y 1 B 35 4 5 6
3 ATOM S SG CYS Y 2 B 76 7 8 9
''')
	monkeypatch.setattr(structures, 'ROOT', tmp_path)
	full = whole.load()
	close = pocket.load(chain='B')
	assert full.deposit == close.deposit == deposit
	assert full.out == tmp_path / 'output/showcase/3PTB'
	assert close.out == tmp_path / 'output/showcase/3PTB_pocket'
	full.require_chains('AB')
	close.require_chains('B')
	close.require_positions((35, 76), chain='B')
	with pytest.raises(ValueError, match='required author chains A'):
		close.require_chains('A')
	with pytest.raises(ValueError, match='required author positions 76 on author chain B with element C'):
		close.require_positions((35, 76), chain='B', element='C')
	with pytest.raises(ValueError, match='required component GLY 35 on author chain A with element C'):
		full.require_component('GLY', number=35, chain='A', element='C')

	full_hash = full.prepare_native_input()
	delivery.publish_render(full.out, {'source': full_hash})
	close_hash = close.prepare_native_input()
	assert close_hash != full_hash == native.sha256(full.source)
	assert (full.out / 'render.json').is_file()


#============================================
def test_clips_check_occupancy_and_conformers_after_selection(tmp_path: pathlib.Path,
	monkeypatch: pytest.MonkeyPatch) -> None:
	"""Validate the rows that can affect the rendered scene and its classroom geometry."""
	inventory = tmp_path / 'examples/showcase/inputs.txt'
	inventory.parent.mkdir(parents=True)
	inventory.write_text('3PTB\n')
	deposit = tmp_path / 'output/inputs/3PTB.cif'
	deposit.parent.mkdir(parents=True)
	model_rows = '''data_3PTB
_entry.id 3PTB
loop_
_atom_site.id
_atom_site.group_PDB
_atom_site.label_atom_id
_atom_site.label_comp_id
_atom_site.auth_comp_id
_atom_site.auth_asym_id
_atom_site.Cartn_x
_atom_site.Cartn_y
_atom_site.Cartn_z
_atom_site.occupancy
_atom_site.pdbx_PDB_model_num
_atom_site.label_alt_id
_atom_site.auth_alt_id
1 ATOM CA GLY GLY A 1 2 3 .5 1 . ?
2 ATOM CA GLY GLY A 4 5 6 ? 1 ? .
3 HETATM O HOH HOH A 7 8 9 0 1 A ?
4 ATOM CA GLY GLY A 7 8 9 1 2 A ?
'''
	monkeypatch.setattr(structures, 'ROOT', tmp_path)
	filtered = structures.Clip('3PTB')
	direct = structures.Clip('3PTB', direct=True)

	deposit.write_text(model_rows + '5 ATOM CA GLY GLY A 7 8 9 0 1 A ?\n')
	assert filtered.load().atoms['_atom_site.id'] == ['1', '2']
	with pytest.raises(ValueError, match='zero-occupancy atom.*use a filtered clip'):
		direct.load()

	deposit.write_text(model_rows + '5 ATOM CA GLY GLY B 7 8 9 1 1 . A\n')
	assert filtered.load(chain='A').atoms['_atom_site.id'] == ['1', '2']
	with pytest.raises(ValueError, match='alternate conformers.*Review the native conformer selection'):
		filtered.load()
	with pytest.raises(ValueError, match='alternate conformers'):
		direct.load()

	deposit.write_text(model_rows)
	assert direct.load().atoms['_atom_site.id'] == ['1', '2']
