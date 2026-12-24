# Canonical Goodsell rendering

The external `goodsell-oxillustrate-rs` CLI is the canonical Goodsell renderer for
this project. It draws atom spheres in SVG, PNG or WebP. Python supplies
the camera or moving coordinates for each frame. Use [MOLSTAR.md](MOLSTAR.md) for
smooth surfaces and interactive views.

## Build and run

Follow [INSTALL.md](../INSTALL.md) to build the renderer, set `illustrate` to its
executable path and choose an input set. Use a build with `--metadata` for animations.
Keep the executable hash and source details with the render record. Tested versions
describe the runs that used them.

For the classroom inputs, run one builder from the project root.

```bash
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

The [original twelve gallery builders](../../README.md#twelve-structures-in-motion) use
shared scene settings from [views.py](../../protein_animator/views.py) with native outline
defaults. The build used here draws SVG with ambient lighting
and hierarchical outlines, then rasterizes the result internally for PNG frames.
Earlier builds used adaptive Goodsell outlines. The executable hash in `render.json`
identifies the build used.

Most builders invoke the CLI once per frame. For a translucent view, the builder also
renders the highlighted atoms alone, using the same camera. [USAGE.md](../USAGE.md)
describes the outputs.
[CODE_ARCHITECTURE.md](../CODE_ARCHITECTURE.md) explains the common camera, crop and
coordinate checks.

## Capsid symmetry tours

The [capsid gallery](../../README.md#icosahedral-virus-capsids) uses the renderer's default
style and fixes the framing for each tour. The builders pass the original mmCIF to the CLI with
`model` set to 1 and `assembly` set to `"1"`. Atom rules select polymer C-alpha sites
by mmCIF label chain. Other builders, such as trypsin, hand off a generated
`selected.cif`. Each capsid retains its native scene and crop metadata for replay.

The [capsid build commands](../../examples/showcase/CAPSIDS.md#build-the-comparison)
produce nine native tours, including three pseudo-T shells, and a synchronized 1080p comparison
MP4 in a 3-by-3 grid. The individual tours write numbered delivery files in
`output/showcase/capsids/`, with frames, scenes and `render.json` in the PDB ID directories.
The comparison reuses those PNG frames and adds labels with `rsvg-convert`.

## Vector illustrations

The [replication fork](../../examples/replication_fork/README.md) calls `illustrate`
with an input mmCIF, a scene JSON and an `.svg` output path. Ambient lighting and
hierarchical outlines are part of the vector artwork. See the
[build command](../INSTALL.md#svg-tools-for-the-replication-series).

The fork's type II gyrase close view draws two transient staggered backbone breaks,
passage of a second duplex and resealing. The [type IB companion](../../examples/replication/TYPE_IB.md)
draws one Top1 nick from 1A31 with the opposite backbone intact, then controlled swivel,
relaxation and resealing. These DNA changes are explanatory art around reviewed protein poses.

The export trims the SVG viewBox while leaving the circle coordinates in the full
canvas. [svg.py](../../protein_animator/svg.py) uses those positions to keep the
binding site fixed as an enzyme tilts. It assigns separate gradient IDs to the
proteins before combining the drawings. Only the final slide frames need
`rsvg-convert`.

## Original examples

Use the separate input set from [examples/download_inputs.sh](../../examples/download_inputs.sh)
for these commands. The GroEL and ATP scripts default to
`../goodsell-oxillustrate-rs/target/release/illustrate` if you omit `--illustrate`.

```bash
source source_me.sh && python3 examples/appearance_3n0g/prepare.py
mkdir -p output/appearance_3n0g/oxillustrate
"$illustrate" output/appearance_3n0g/selected.cif \
  --scene examples/appearance_3n0g/oxillustrate.json \
  --output output/appearance_3n0g/oxillustrate/still.png
source source_me.sh && python3 examples/groel_rotation/render_oxillustrate.py --illustrate "$illustrate"
source source_me.sh && python3 tools/encode_loop.py output/groel_rotation_oxillustrate/frames
```

Add `--alpha` to the GroEL rendering command for transparent source frames under
`output/groel_rotation_alpha/`. The [GroEL guide](../../examples/groel_rotation/README.md)
also covers the separate 20-second course version. See the
[ATP synthase guide](../../examples/atp_synthase_motor/README.md) for the fixed camera,
authored rotor motion and cutaway.

The verification run preserved build provenance under
`output/groel_rotation_oxillustrate/provenance/`: `build.json`, the source diff and a copy of native
build inputs. The helper records executable, input and settings hashes in its metadata; it does
not create the source snapshot. Retain that snapshot and binary hash alongside HEAD for a dirty
source checkout.

The GroEL helper retains `frames/frame_000.png` through `frame_124.png`, corresponding native
`scenes/frame_000.json` through `frame_124.json`, `illustrate.log` and `render.json`. The encoder
adds MP4, GIF, animated WebP and a poster in the same parent directory.

## Native scene contract

The CLI takes positional local input, `--scene` JSON and `--output` SVG, PNG or WebP. Native input support
includes mmCIF, PDB and PDBML; model and assembly selection are explicit native capabilities.
Scene rules control selection/coloring, orientation and framing. Current native output always
trims; `trim:false` is obsolete and rejected. Optional `--metadata PATH` writes
`{"canvas":[width,height],"crop_origin":[left,top]}`. The native `render_with_bounds` API preserves
the same image and crop origin; the existing `render` API keeps its image-only contract. Reinsert
each cropped RGBA image at that origin on the declared common canvas without an extra alpha mask.
Keep one rotation origin, scale and depth-safe framing across frames; never independently center
trimmed images. Current source subtracts `framing.center`; use current implementation
rather than stale additive descriptions when translating a world-space rotation origin.

The 3N0G/GroEL scenes use model 1, no assembly expansion, opaque white and a declared 640 x 640
canvas. Direct 3N0G CLI output is trimmed, so its PNG dimensions can differ. GroEL's
helper reconstructs that canvas from metadata; `--alpha` requests native transparent background.
`background:null` or an omitted background yields straight alpha; explicit RGB yields opaque
output. Do not derive transparency by removing white molecular pixels.
The GroEL framing uses a fixed rotated origin plus positive depth. Native depth-fog normalization
varies per frame; equal front/back lightness of 1 disables that fog while retaining native shadows.
[Scientific verification](../active_plans/reports/oxillustrate_science.md) independently confirms
native identities, coordinate fidelity and all-frame geometry. Visual and playback evidence are
separate.

The GroEL scene uses `assembly: null` for the already-expanded fourteen-chain input.
Keep the original structural files and their hashes. Both GroEL turns and the gallery save
editable per-frame JSON scenes and use the same native framing and crop helpers.
[native.py](../../protein_animator/native.py)

Historical commands and measured render/replay evidence are recorded in
[oxillustrate_render.md](../active_plans/reports/oxillustrate_render.md). The observed version was
`illustrate 26.11.0`, built from a dirty current checkout whose build inputs and binary were
preserved. The full GroEL replay took 54.08 seconds, with 340,590,592 bytes maximum RSS; encoding
took 17.67 seconds. All 125 PNGs, encoded media, poster and still reproduced byte-for-byte on
this Mac. That historical build supported disabled trimming; its receipt does not establish
current-source replay or acceptance of the new alpha/metadata route. This is an observed local
result, not a cross-platform pixel-identity requirement.

Example selections, commands and settings are recorded in the
[GroEL example](../../examples/groel_rotation/README.md),
[3N0G example](../../examples/appearance_3n0g/README.md) and
[integration ledger](../active_plans/workstreams/oxillustrate_integration.md).
Rendering, scientific fidelity, playback and fresh-process reproduction remain separate checks;
completed historical Mol* checks do not establish new Rust output acceptance. The historical Rust
integration passed actual Chromium WebP/GIF/MP4 motion and natural MP4 loop checks, plus actual
LibreOffice 26.2.7.3 MP4 slideshow motion. Exact Impress pacing and animated WebP in Impress were not measured
for this integration. Fresh specification, quality and integration review remain separate.

The [ATP example](../../examples/atp_synthase_motor/README.md) retains full and display-cutaway
mmCIF handoffs, native protein pixels and labels/membrane context on one 480 x 720 RGBA canvas.
The staging basis is fitted from the deposited c-ring, F1 head and subunit a. The camera determinant
is +1, preserving molecular handedness. A reflected camera can preserve distances while mirroring
molecules. See
[atp_synthase_render.md](../active_plans/reports/atp_synthase_render.md) and
[atp_synthase_science_verification.md](../active_plans/reports/atp_synthase_science_verification.md).

[atp_synthase_replay.md](../active_plans/reports/atp_synthase_replay.md) separately records a local
fresh-process replay of the ATP delivery and both native-alpha source sequences from preserved
inputs. Scientific handoffs, frames, ATP media and the gallery reproduced exactly in that run.
The report describes the limits for elapsed metadata, appended logs, generated Mol* state and
independent diagnostics.

## Licenses and attribution

The sibling implementation's source is AGPL-3.0-only; its documentation is CC-BY-4.0. It is built
and invoked externally, not bundled or relicensed under this repository's LGPL source license.
Retain the renderer's own license and attribution when distributing it. The method follows
Goodsell, Autin and Olson (2019), *Illustrate: Software for Biomolecular Illustration*.
[ILLUSTRATE.md](ILLUSTRATE.md) preserves the historical Fortran reference and its separate terms.
