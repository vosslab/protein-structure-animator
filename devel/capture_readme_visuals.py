#!/usr/bin/env python3
"""Refresh README images from the example frames available on this machine.

Run: source source_me.sh && python3 devel/capture_readme_visuals.py
Requires Pillow with WebP support. Each clip keeps one fixed canvas and framing.
The capsid comparison preview also requires FFmpeg.
Molecular images are never enlarged or re-rendered here.
"""

# Standard Library
import json
import shutil
import hashlib
import pathlib
import tempfile
import datetime
import subprocess

# PIP3 modules
import PIL.Image
import PIL.features

# local repo modules
import builders.build_capsid_comparison
import examples.replication.render

# ASVS 5.3.2: generated paths are fixed relative to this repository.
ROOT = pathlib.Path(subprocess.run(
	["git", "rev-parse", "--show-toplevel"], cwd=pathlib.Path(__file__).resolve().parent,
	check=True, capture_output=True, text=True,
).stdout.strip())
ASSETS = ROOT / "docs/animations"


#============================================
def framed_image(
	path: pathlib.Path, size: tuple[int, int], crop: tuple[int, int, int, int],
) -> PIL.Image.Image:
	"""Fit a whole-motion crop into one transparent canvas without enlarging it."""
	with PIL.Image.open(path) as image:
		protein = image.convert("RGBA").crop(crop)
	protein.thumbnail(size, PIL.Image.Resampling.LANCZOS)
	frame = PIL.Image.new("RGBA", size, (0, 0, 0, 0))
	frame.paste(protein, ((size[0] - protein.width) // 2, (size[1] - protein.height) // 2))
	return frame


#============================================
def union_crop(sources: list[pathlib.Path]) -> tuple[int, int, int, int]:
	"""Validate all RGBA frames and retain every visible pixel with ten-pixel padding."""
	with PIL.Image.open(sources[0]) as image:
		size = image.size
	left, top, right, bottom = size[0], size[1], 0, 0
	for path in sources:
		with PIL.Image.open(path) as image:
			if image.size != size or image.mode != "RGBA":
				raise ValueError(f"Expected fixed-size native RGBA frames: {path}")
			alpha = image.getchannel("A")
			bounds = alpha.getbbox()
			if bounds is None or alpha.getextrema()[0] != 0:
				raise ValueError(f"Expected visible content and true transparent background: {path}")
			left, top = min(left, bounds[0]), min(top, bounds[1])
			right, bottom = max(right, bounds[2]), max(bottom, bounds[3])
	return left - 10, top - 10, right + 10, bottom + 10


#============================================
def save_pair(work: pathlib.Path, frames: list[PIL.Image.Image], durations: list[int],
	animation: str, poster: str, still: int = 0) -> None:
	"""Write an infinite WebP loop and one matching reduced-motion view."""
	animation_path = work / pathlib.Path(animation).name
	poster_path = work / pathlib.Path(poster).name
	frames[0].save(animation_path, save_all=True, append_images=frames[1:],
		quality=90, loop=0, duration=durations)
	frames[still].save(poster_path, quality=90)
	for staged, name in ((animation_path, animation), (poster_path, poster)):
		size = staged.stat().st_size
		if size >= 20 * 1024 * 1024:
			raise ValueError(f"README asset must be under 20 MiB: {name}")
		destination = ASSETS / name
		destination.parent.mkdir(parents=True, exist_ok=True)
		shutil.copyfile(staged, destination)
		print(f"Wrote {destination.relative_to(ROOT)} ({size} bytes)")


#============================================
def classroom_previews(work: pathlib.Path) -> None:
	"""Preserve the builders' union crops and choose a useful still from each loop."""
	for short_name, _ in examples.replication.render.ANIMATIONS:
		name = 'replication_' + short_name
		classroom_preview(work, name, name, None)
	classroom_preview(work, 'replication/closeups', 'replication_closeups', None, frame_digits=4)
	for folder, name, still in (
		("quaternary/2HHB", "hemoglobin", 38),
		("quaternary/1BKV", "collagen", 75),
		("showcase/1TIM", "isomerase", 14),
		("showcase/3PTB", "trypsin", 0),
		("showcase/1LYZ", "lysozyme", 23),
		("showcase/1MBN", "myoglobin", 35),
		("showcase/1BNA", "dna", 37),
		("showcase/1AOI", "nucleosome", 10),
		("showcase/1EHZ", "trna", 0),
		("showcase/1UBQ", "ubiquitin", 20),
		("showcase/1GFL", "gfp", 40),
		("showcase/1CRN", "crambin", 10),
	):
		classroom_preview(work, folder, name, still)


#============================================
def capsid_previews(work: pathlib.Path) -> None:
	"""Capture the individual capsid loops and the synchronized comparison."""
	for builder in builders.build_capsid_comparison.TOURS:
		capsid = builder.CAPSID
		classroom_preview(work, "showcase/" + capsid.code, capsid.media_path.as_posix(), 0, size=(336, 336))
	capsid_comparison_preview(work)


#============================================
def capsid_comparison_preview(work: pathlib.Path) -> None:
	"""Sample the 20 fps comparison movie at 10 fps from its opening frame."""
	movie = ROOT / "output/showcase/capsids.mp4"
	if not movie.is_file():
		return
	fps = 10
	with tempfile.TemporaryDirectory(prefix="capsid_comparison_", dir=work) as scratch:
		directory = pathlib.Path(scratch)
		subprocess.run([
			"ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-i", movie,
			"-vf", f"fps={fps},scale=1152:648:flags=lanczos", directory / "frame_%06d.png",
		], check=True)
		frames = []
		for path in sorted(directory.glob("frame_*.png")):
			with PIL.Image.open(path) as image:
				frames.append(image.copy())
		durations = [1000 // fps] * len(frames)
		save_pair(directory, frames, durations,
			"capsids/capsid_comparison_demo.webp", "capsids/capsid_comparison_poster.webp")


#============================================
def classroom_preview(work: pathlib.Path, folder: str, name: str, still: int | None,
	frame_digits: int = 3, size: tuple[int, int] = (192, 192)) -> None:
	"""Use a gallery sample index or the replication builder's selected source frame."""
	directory = ROOT / "output" / folder
	record = directory / "render.json"
	if not record.is_file():
		return
	render = json.loads(record.read_text())
	step = 1 if render["fps"] == 10 else 2
	if still is None:
		still = render["preview_frame"] // step
		size = (896, 448)
	frames = []
	for i in range(0, render["frames"], step):
		with PIL.Image.open(directory / "frames" / f"frame_{i:0{frame_digits}d}.png") as image:
			image.thumbnail(size, PIL.Image.Resampling.BICUBIC)
			frames.append(image.copy())
	durations = [1000 * step // render["fps"]] * len(frames)
	save_pair(work, frames, durations, name + "_demo.webp", name + "_poster.webp", still)


#============================================
def main() -> None:
	"""Leave the Markdown and all previews without source frames intact."""
	if not PIL.features.check("webp"):
		raise RuntimeError("Install Pillow with WebP support before capturing README visuals.")
	# Sample the five-second source uniformly without duplicating the loop endpoint.
	indices = [round(index * 125 / 60) for index in range(60)]
	durations = [round((index + 1) * 1000 / 12) - round(index * 1000 / 12)
		for index in range(60)]
	records = []
	with tempfile.TemporaryDirectory(prefix="protein_readme_") as temporary:
		work = pathlib.Path(temporary)
		classroom_previews(work)
		capsid_previews(work)
		for example, animation, size in (
			("atp_synthase_motor", "atp_synthase_motor", (480, 720)),
			("groel_rotation_alpha", "groel_rotation_alpha", (640, 480)),
			("hexokinase_closure_alpha", "hexokinase_closure_alpha", (360, 540)),
		):
			directory = ROOT / "output" / example / "frames"
			if not directory.is_dir():
				continue
			sources = [directory / f"frame_{index:03d}.png" for index in range(125)]
			if sorted(directory.glob("frame_*.png")) != sources:
				raise ValueError(f"Expected exactly 125 sequential native frames: {directory}")
			crop = union_crop(sources)
			frames = [framed_image(sources[index], size, crop) for index in indices]
			poster = animation + "_poster.webp"
			animation += ".webp"
			save_pair(work, frames, durations, animation, poster)
			digest = hashlib.sha256(b"".join(source.read_bytes() for source in sources)).hexdigest()
			print(f"Source SHA256 (125 frames): {directory.relative_to(ROOT)} {digest}")
			records.append({"source": str(directory.relative_to(ROOT)), "source_sha256": digest,
				"crop": crop, "size": size, "animation": animation, "poster": poster})
	if records:
		evidence = ROOT / "output/atp_synthase_gallery"
		evidence.mkdir(exist_ok=True)
		(evidence / "capture_manifest.json").write_text(json.dumps(records, indent=2) + "\n")
	print(f"Captured {datetime.datetime.now(datetime.UTC).isoformat()}")


if __name__ == "__main__":
	main()
