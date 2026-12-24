"""Validate and render the deposited GroEL assembly for both rotation examples."""

import json
import time
import pathlib
import subprocess
import collections

import numpy

import protein_animator.inputs as inputs
import protein_animator.native as native
import protein_animator.views as views
import protein_animator.delivery as delivery


def input_coordinates(filename: pathlib.Path) -> tuple[numpy.ndarray, dict]:
	"""Select the model-1 protein in the expanded assembly and report the actual counts."""
	data, coordinates = inputs.read_assembly(filename, '1OEL', filename.with_name('1oel.cif'))
	groups = data['_atom_site.group_PDB']
	models = data['_atom_site.pdbx_PDB_model_num']
	components = data['_atom_site.label_comp_id']
	author_components = data.get('_atom_site.auth_comp_id', components)
	elements = data['_atom_site.type_symbol']
	label_alts = data['_atom_site.label_alt_id']
	author_alts = data.get('_atom_site.auth_alt_id', label_alts)
	keep = []
	waters = hydrogens = 0
	for i, group in enumerate(groups):
		if int(models[i]) != 1:
			continue
		component = author_components[i]
		if component in ('.', '?'):
			component = components[i]
		if component in ('HOH', 'DOD', 'WAT'):
			waters += 1
			continue
		if group != 'ATOM':
			raise ValueError(f'Unexpected non-water component {component}; review model 1 before rendering')
		if label_alts[i] not in ('.', '?') or author_alts[i] not in ('.', '?'):
			raise ValueError('Unexpected alternate conformers; review native selection before rendering')
		# Match native selection, which omits hydrogen and deuterium by default.
		if elements[i].upper() in ('H', 'D'):
			hydrogens += 1
			continue
		keep.append(i)
	chains = collections.Counter(data['_atom_site.auth_asym_id'][i] for i in keep)
	expected = {chain for base in 'ABCDEFG' for chain in (base, f'{base}-2')}
	if set(chains) != expected:
		raise ValueError(f'Expected complete fourteen-chain GroEL assembly in model 1: {chains}')
	counts = {'protein_atoms': len(keep), 'chains': dict(chains), 'omitted_waters': waters,
		'omitted_hydrogens': hydrogens}
	return coordinates[keep], counts


#============================================
def render_rotation(binary: pathlib.Path, source: pathlib.Path, template_path: pathlib.Path,
	output: pathlib.Path, *, frame_count: int, fps: int, alpha: bool = False,
	atom_rules: list[dict] | None = None) -> dict:
	"""Render a full turn on the native canvas and return its completion record."""
	input_hash, binary_hash = native.sha256(source), native.sha256(binary)
	template_hash = native.sha256(template_path)
	coordinates, counts = input_coordinates(source)
	framing = native.fixed_framing(coordinates)
	scene = json.loads(template_path.read_text())
	if alpha:
		scene['background'] = None
	if atom_rules is not None:
		scene['atom_rules'] = atom_rules
	poses = views.orbit(scene['orientation'], scene['atom_rules'], frame_count)
	frames, scenes = output / 'frames', output / 'scenes'
	frames.mkdir(parents=True, exist_ok=True)
	scenes.mkdir(exist_ok=True)
	delivery.invalidate_render(output)
	started = time.monotonic()
	with (output / 'illustrate.log').open('w') as log:
		for index, pose in enumerate(poses):
			scene['orientation'] = pose.angles
			scene['framing'] = native.fixed_pose(pose.angles, framing)
			stem = f'frame_{index:03d}'
			frame_path, bounds_path = frames / f'{stem}.png', scenes / f'{stem}_bounds.json'
			native.render_frame(binary, source, scene, scenes / f'{stem}.json', bounds_path,
				frame_path, log=log)
			native.restore_canvas(frame_path, bounds_path, alpha)
			print(f'Rendered {index + 1}/{frame_count}', flush=True)
	version = subprocess.check_output([binary, '--version'], text=True).strip()
	if (native.sha256(source) != input_hash or native.sha256(binary) != binary_hash
		or native.sha256(template_path) != template_hash):
		raise ValueError('Input, renderer or template changed during rendering; repeat with stable files')
	delivery.prune_numbered_files(frames, frame_count)
	expected = {f'frame_{index:03d}.png' for index in range(frame_count)}
	if {path.name for path in frames.glob('frame_*.png')} != expected:
		raise ValueError('Unexpected PNG frame sequence: inspect the dedicated frames directory')
	delivery.prune_numbered_files(scenes, frame_count, suffix='.json')
	delivery.prune_numbered_files(scenes, frame_count, suffix='_bounds.json')
	origin, scale, depth = framing
	source_name = source.relative_to(native.ROOT) if source.is_relative_to(native.ROOT) else source
	record = {'input': str(source_name), 'input_sha256': input_hash,
		'executable': str(binary), 'executable_sha256': binary_hash, 'version': version,
		'template_sha256': template_hash, 'model': 1, 'counts': counts, 'frames': frame_count,
		'fps': fps, 'seconds': frame_count / fps,
		'dimensions': [native.CANVAS_SIZE, native.CANVAS_SIZE],
		'transparent_background': alpha,
		'motion': 'rigid viewpoint rotation; no conformational change or measured kinetics',
		'origin_angstrom': origin.tolist(), 'scale_pixels_per_angstrom': scale,
		'depth_angstrom': depth, 'wall_seconds': time.monotonic() - started}
	return record
