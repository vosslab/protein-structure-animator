"""Compose native protein_svg artwork on a fixed vector canvas."""

import json
import pathlib
import subprocess
import xml.etree.ElementTree as ET

import numpy

import protein_animator.native as native


def protein(binary: pathlib.Path, source: pathlib.Path, settings: pathlib.Path,
	origin: list[float], scene: dict) -> str:
	"""Keep the chosen molecular pivot at (0, 0) even as the SVG viewBox changes."""
	center = native.rotated(numpy.array(origin), scene['orientation'])
	center[2] += scene['width'] / scene['framing']['scale']
	scene['framing']['center'] = center.tolist()
	settings.write_text(json.dumps(scene, indent=2) + '\n')
	svg = subprocess.check_output([binary, source, settings], text=True)
	# Rust trims the viewBox but leaves all geometry in original canvas coordinates.
	# Prefix the gradient and group IDs so two enzymes can share a document.
	prefix = 'p' + source.stem + '-'
	svg = svg.replace('id="', f'id="{prefix}').replace('url(#', f'url(#{prefix}')
	root = ET.fromstring(svg)
	root.tag = 'g'
	shift = f"translate({-scene['width'] / 2} {-scene['height'] / 2})"
	root.attrib = {'id': 'p' + source.stem, 'transform': shift}
	ET.register_namespace('', 'http://www.w3.org/2000/svg')
	# Keep gradients outside the pose. Otherwise SVG <use> clones all of them on every tick.
	art = ''
	for gradients in root.findall('{*}defs'):
		root.remove(gradients)
		art += ET.tostring(gradients, encoding='unicode')
	art += ET.tostring(root, encoding='unicode')
	return art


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
