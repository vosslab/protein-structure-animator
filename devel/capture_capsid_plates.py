#!/usr/bin/env python3
"""Recapture the capsid teaching plates from the reviewed native scenes and SVG overlays."""

# Standard Library
import pathlib
import tempfile
import subprocess

# PIP3 modules
import PIL.Image

# Local repo modules
import protein_animator.cli as cli
import protein_animator.svg as svg
import protein_animator.native as native
import protein_animator.structures as structures


FIGURES = native.ROOT / 'docs/figures'
SOURCES = FIGURES / 'capsid_plates'


#============================================
def native_panel(binary: pathlib.Path, source: pathlib.Path, scene: str,
	work: pathlib.Path) -> PIL.Image.Image:
	"""Restore the native transparent raster to its original 640-square canvas."""
	image = work / f'{scene}.png'
	bounds = work / f'{scene}.bounds.json'
	subprocess.run([binary, source, '--scene', SOURCES / f'{scene}.json',
		'--output', image, '--metadata', bounds], check=True)
	return native.canvas_image(image, bounds, alpha=True)


#============================================
def finish_plate(figure: PIL.Image.Image, name: str, work: pathlib.Path) -> pathlib.Path:
	"""Apply the editable annotation layer and encode the finished WebP."""
	labels = work / f'{name}.png'
	svg.render((SOURCES / f'{name}.svg').read_text(), labels)
	with PIL.Image.open(labels) as overlay:
		figure.alpha_composite(overlay.convert('RGBA'))
	plate = work / f'{name}.webp'
	figure.convert('RGB').save(plate, quality=90, method=6)
	return plate


#============================================
def axes_plate(binary: pathlib.Path, source: pathlib.Path, work: pathlib.Path) -> pathlib.Path:
	"""Crop each dwell around the same native pivot and enlarge by the same amount."""
	figure = PIL.Image.new('RGBA', (1344, 615), '#fbfcfd')
	for left, axis in ((24, 'fivefold'), (464, 'twofold'), (904, 'threefold')):
		panel = native_panel(binary, source, f'1cwp_{axis}', work)
		# The SVG markers use this full-canvas crop and the placement below.
		closeup = panel.crop((192, 216, 448, 424)).resize((416, 338), PIL.Image.Resampling.LANCZOS)
		figure.alpha_composite(closeup, (left, 174))
	return finish_plate(figure, 'capsid_axes', work)


#============================================
def handedness_plate(binary: pathlib.Path, hk97: pathlib.Path, sv40: pathlib.Path,
	work: pathlib.Path) -> pathlib.Path:
	"""Place each edge-midpoint view at native size beneath its lattice walk."""
	figure = PIL.Image.new('RGBA', (1440, 882), 'white')
	for left, source in ((40, hk97), (760, sv40)):
		panel = native_panel(binary, source, source.stem.lower(), work)
		figure.alpha_composite(panel, (left, 176))
	return finish_plate(figure, 'capsid_handedness', work)


#============================================
def trimers_plate(binary: pathlib.Path, sputnik: pathlib.Path, stiv: pathlib.Path,
	work: pathlib.Path) -> pathlib.Path:
	"""Place matched threefold close-ups at their native 3.5 pixels per angstrom."""
	figure = PIL.Image.new('RGBA', (1440, 936), 'white')
	for left, source in ((40, sputnik), (760, stiv)):
		panel = native_panel(binary, source, f'{source.stem.lower()}_threefold', work)
		figure.alpha_composite(panel, (left, 176))
	return finish_plate(figure, 'capsid_trimers', work)


#============================================
def main() -> None:
	"""Render into temporary storage and publish after all plates have encoded."""
	binary = cli.renderer(__doc__)
	ccmv = structures.original('1CWP')
	hk97 = structures.original('1OHG')
	sv40 = structures.original('1SVA')
	sputnik = structures.original('3J26')
	stiv = structures.original('3J31')
	with tempfile.TemporaryDirectory(prefix='capsid_plates_', dir=native.ROOT / 'output') as folder:
		work = pathlib.Path(folder)
		plates = (
			axes_plate(binary, ccmv, work),
			handedness_plate(binary, hk97, sv40, work),
			trimers_plate(binary, sputnik, stiv, work),
		)
		for plate in plates:
			destination = plate.replace(FIGURES / plate.name)
			print(f'Wrote {destination.relative_to(native.ROOT)}')


if __name__ == '__main__':
	main()
