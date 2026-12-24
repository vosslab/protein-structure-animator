"""Compose native illustrate SVGs on a fixed vector canvas."""

import json
import pathlib
import re
import subprocess

import numpy

import protein_animator.native as native


def protein(binary: pathlib.Path, source: pathlib.Path, settings: pathlib.Path,
	origin: list[float], scene: dict, *, check_viewbox: bool = False) -> str:
	"""Keep the chosen molecular pivot at (0, 0) even as the SVG viewBox changes."""
	center = native.rotated(numpy.array(origin), scene['orientation'])
	center[2] += scene['width'] / scene['framing']['scale']
	scene['framing']['center'] = center.tolist()
	settings.write_text(json.dumps(scene, indent=2) + '\n')
	drawing_path = settings.with_suffix('.svg')
	subprocess.run([binary, source, '--scene', settings, '--output', drawing_path], check=True)
	svg = drawing_path.read_text()
	if check_viewbox:
		_validate_viewbox(svg, scene)
	# Rust trims the viewBox but leaves all geometry in original canvas coordinates.
	# Prefix the gradient and group IDs so two enzymes can share a document.
	prefix = 'p' + settings.stem + '-'
	svg = svg.replace('id="', f'id="{prefix}').replace('url(#', f'url(#{prefix}')
	# Keep the native markup intact, dropping only the outer SVG viewport.
	_, viewport = svg.split('<svg ', 1)
	body, _ = viewport.split('>', 1)[1].rsplit('</svg>', 1)
	shift = f"translate({-scene['width'] / 2} {-scene['height'] / 2})"
	# Keep gradients outside the pose. Otherwise SVG <use> clones all of them on every tick.
	definitions, end, drawing = body.rpartition('</defs>')
	art = definitions + end + f'<g id="p{settings.stem}" transform="{shift}">{drawing}</g>'
	return art


def _validate_viewbox(svg: str, scene: dict) -> None:
	"""Reject a native crop that reaches the requested square projection edge."""
	match = re.search(r'<svg\b[^>]*\bviewBox="([^"]+)"', svg)
	if match is None:
		raise ValueError('Native SVG has no viewBox for replication viewport validation.')
	viewbox = tuple(float(value) for value in match.group(1).split())
	if len(viewbox) != 4:
		raise ValueError(f'Native SVG viewBox needs four values: {match.group(1)!r}')
	x, y, width, height = viewbox
	scene_width, scene_height = scene['width'], scene['height']
	if x <= 0 or y <= 0 or x + width >= scene_width or y + height >= scene_height:
		raise ValueError(
			'Native SVG viewBox reaches the replication scene edge: '
			f'viewBox={viewbox}, scene={scene_width}x{scene_height}.')


def loop(poses: list[str], frames: list[str], seconds: int, still: int) -> str:
	"""Switch frames with one SVG animation, using an editable still as the fallback."""
	art = '<defs>\n' + '\n'.join(poses)
	art += ''.join(f'<g id="f{i}">{frame}</g>\n' for i, frame in enumerate(frames))
	art += f'</defs>\n<use xlink:href="#f{still}">'
	refs = ';'.join(f'#f{i}' for i in range(len(frames)))
	art += f'<animate attributeName="xlink:href" values="{refs}" calcMode="discrete"'
	art += f' dur="{seconds}s" repeatCount="indefinite"/></use>'
	return art


def render(scene: str, path: pathlib.Path) -> None:
	"""Rasterize the final composition directly, keeping its transparent background."""
	subprocess.run(['rsvg-convert', '-o', path], input=scene.encode(), check=True)
