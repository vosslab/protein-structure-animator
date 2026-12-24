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
@pytest.mark.parametrize('revised_ligand', ['', '2 HETATM C BEN A 4 5 6 1 2\n'],
	ids=['removed', 'model-two-only'])
def test_trypsin_preflight_preserves_completed_render(tmp_path: pathlib.Path,
	monkeypatch: pytest.MonkeyPatch, revised_ligand: str) -> None:
	"""Reject a revision without model-1 benzamidine before changing prior outputs."""
	inventory = tmp_path / 'examples/showcase/inputs.txt'
	inventory.parent.mkdir(parents=True)
	inventory.write_text('3PTB\n')
	deposit = tmp_path / 'output/inputs/3PTB.cif'
	deposit.parent.mkdir(parents=True)
	model_one = '''data_3PTB
_entry.id 3PTB
loop_
_atom_site.id
_atom_site.group_PDB
_atom_site.type_symbol
_atom_site.label_comp_id
_atom_site.auth_asym_id
_atom_site.Cartn_x
_atom_site.Cartn_y
_atom_site.Cartn_z
_atom_site.occupancy
_atom_site.pdbx_PDB_model_num
1 HETATM CA CA A 1 2 3 1 1
'''
	deposit.write_text(model_one + '2 HETATM C BEN A 4 5 6 1 1\n')
	monkeypatch.setattr(structures, 'ROOT', tmp_path)
	with unittest.mock.patch.object(views, 'render_framed_views') as render:
		build_trypsin.build(tmp_path / 'unused_illustrate')
		render.assert_called_once()
	out = structures.output_directory('3PTB')
	selected = out / 'selected.cif'
	delivery.publish_render(out, {'source': native.sha256(selected)})
	record = out / 'render.json'
	completed = selected.read_bytes(), record.read_bytes()

	deposit.write_text(model_one + revised_ligand)
	with unittest.mock.patch.object(views, 'render_framed_views') as render:
		with pytest.raises(ValueError, match='required component BEN'):
			build_trypsin.build(tmp_path / 'unused_illustrate')
		render.assert_not_called()
	assert (selected.read_bytes(), record.read_bytes()) == completed
