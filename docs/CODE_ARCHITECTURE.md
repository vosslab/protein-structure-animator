# Code architecture

## Overview

Each classroom animation has a runnable script in [builders/](../builders/). The script
chooses the structures, colors and motion. The Python library in
[protein_animator/](../protein_animator/) handles work the builders share. The library
does not import builders. A single clip and the full gallery use the same `build(binary)`
function for each molecule.

## Major components

- [source_me.sh](../source_me.sh) puts the checkout root on `PYTHONPATH` so a directly
  invoked script can import the library. [cli.py](../protein_animator/cli.py) resolves
  `--illustrate` for every builder.
- [examples/showcase/render.py](../examples/showcase/render.py) builds the original twelve
  animations, calls [render_capsids.py](../examples/showcase/render_capsids.py) for nine
  tours, their comparison and `capsids.html`. It then generates the full gallery and copies
  the quaternary comparison page. The pages play local MP4s.
- [structures.py](../protein_animator/structures.py) checks the original file hash and
  selects atom rows with Biopython. [views.py](../protein_animator/views.py) creates the
  native JSON scenes and invokes the external Rust renderer for each view.
- [native.py](../protein_animator/native.py) supplies NumPy rotation and framing math,
  SHA-256 hashing and Pillow canvas restoration. Both GroEL scripts also use it.
- [svg.py](../protein_animator/svg.py) places native SVG proteins by a molecular pivot,
  builds a vector loop and passes complete illustrations to `rsvg-convert`.
- [delivery.py](../protein_animator/delivery.py) runs [tools/encode_loop.py](../tools/encode_loop.py)
  as a command. The encoder checks the PNG sequence, calls FFmpeg and saves the poster.
  This keeps the encoder usable on its own, as described in
  [tools/TOOLS_README.md](../tools/TOOLS_README.md).

## Data flow through trypsin

1. [download_inputs.sh](../examples/showcase/download_inputs.sh) fetches missing mmCIF
   files and checks [inputs.sha256](../examples/showcase/inputs.sha256).
   [build_trypsin.py](../builders/build_trypsin.py) requests `output/inputs/3PTB.cif`.
2. The library drops waters and zero-occupancy rows. It writes `selected.cif` under
   `output/showcase/3PTB/` and compares every selected atom field after reading it back.
   Hemoglobin and collagen use a different handoff. Their native scenes omit unwanted
   residues while the renderer reads the original files directly.
3. The builder points the camera at benzamidine and offsets the viewing angle by 26 degrees.
   `orbit` produces 160 views. A 22-degree swing to either side keeps the pocket visible.
   The atoms stay fixed.
4. The library starts from [oxillustrate.json](../examples/groel_rotation/oxillustrate.json).
   It sets a transparent background, atom rules, orientation and framing. Each rotation
   has determinant +1, preserving handedness. One origin, scale and depth cover the motion.
5. Rust draws each pose with its vector renderer and exports a trimmed PNG.
   The library pastes it at the recorded crop origin on a
   640 x 640 transparent canvas. One padded rectangle enclosing all frames then sets the
   final size. Centering each trimmed frame separately would make the molecule drift.
6. The library compares the coordinate and renderer hashes before and after rendering.
   If either changed, it stops before encoding. Otherwise the encoder receives 160 frames
   at 16 fps. The library writes the saved hashes, selected atom count, crop, size and timing
   to `render.json`. Here the coordinate hash identifies `selected.cif`. The manifest
   identifies the deposit.

## Revealing a buried feature

A `View` holds camera angles and atom rules. For example, [build_dna.py](../builders/build_dna.py)
changes the rules to move a pink highlight along the helix. Only the colors change along
the sequence. The camera turns around fixed coordinates.

[build_gfp.py](../builders/build_gfp.py) uses two renders per frame. The first shows the whole
barrel. The second shows just residues 57-74. Both use the same origin, angle and scale.
[views.py](../protein_animator/views.py) restores each layer to the native canvas before
blending with premultiplied alpha. This keeps the segment in place while the barrel fades.
Myoglobin, crambin and triose phosphate isomerase use the same method.

## Building the capsid comparison

Each capsid builder chooses the deposited label chains, colors and sphere radius. Its
`Capsid` records the reviewed `h` and `k` steps independently of the coat palette.
Those steps determine the triangulation number and lattice class.
[capsid_shell.py](../protein_animator/capsid_shell.py) checks the original mmCIF
and uses the deposited assembly operations to find the common center and framing radius.
`Shell.copy_centers` stores the assembly-space C-alpha centroid for each label chain
and operation ID.
[icosahedral.py](../protein_animator/icosahedral.py) derives adjacent fivefold, twofold and
threefold views from the deposited rotations and closes the camera loop.
[capsids.py](../protein_animator/capsids.py) sets the shared 240-frame timing at 20 fps, applies the polymer
C-alpha selection through scene rules and passes the original mmCIF to
[views.py](../protein_animator/views.py) for native assembly 1 expansion in model 1.
The source hash in each `render.json` identifies the original file.

[build_capsid_comparison.py](../builders/build_capsid_comparison.py) provides
`read_completed_tour`, which checks a tour's triangulation, timing, symmetry stops and
crop bounds. The comparison uses each saved crop origin to center the camera pivot
in a 3 x 3 grid and adds axis cues, lattice labels and step diagrams.
[render_capsids.py](../examples/showcase/render_capsids.py) sends the
same axis stop times and lattice data to both gallery pages built from
[index.html](../examples/showcase/index.html). The pages use the class data to filter capsids.
See [CAPSIDS.md](../examples/showcase/CAPSIDS.md#build-the-comparison) for the build commands.

The optional figure scripts run independently.
[capture_capsid_plates.py](../devel/capture_capsid_plates.py) renders the symmetry,
handedness and trimer plates. [capture_capsid_walks.py](../devel/capture_capsid_walks.py) reuses
`read_completed_tour` and `Shell.copy_centers` to mark lattice walks on the saved twofold views. See
[figures/capsid_plates/README.md](figures/capsid_plates/README.md) for the figure methods.

## Composing the replication animations

The seven bacterial builders in [builders/](../builders/) stage origin, fork, priming, leading,
lagging, maturation and termination. [type_ii_gate.py](../protein_animator/type_ii_gate.py)
draws staggered cuts in both DNA backbones, keeps bases on their moving fragments, passes a
duplex through the cuts and reseals them for both *E. coli* gyrase and Topo IV.
[gyrase.py](../protein_animator/gyrase.py) supplies the fork's eight-second cutaway before its
overview shows strain relaxation. The termination builder maps that shared gate motion onto its
shorter local time. The separate
[build_replication_top1.py](../builders/build_replication_top1.py) companion stages a human
type IB nick, controlled swivel and resealing from 1A31. Each builder owns its lesson sequence
and selects editable stills.
[replication_proteins.py](../protein_animator/replication_proteins.py) maps a short role name to
reviewed author chains, an optional asymmetric-unit choice, colors, pivot and camera. This keeps a
reused protein registered consistently without merging the lessons into one builder.

The optional [build_replication_closeups.py](../builders/build_replication_closeups.py) builder
renders a separate 40-second, 20 fps protein-only reel. Its eight five-second close-ups reuse the
motion registry and the chapter encoder. Each role receives one whole-motion union box from its
native samples, retaining the registered pivot while its view remains stable. The reel writes
`output/replication/protein_motion.mp4` and keeps its native handoffs in
`output/replication/closeups/`.

[motion_sites.py](../protein_animator/motion_sites.py) selects first-model polymer C-alpha sites,
resolves alternate conformers and matches paired deposits by author chain, label sequence ID and
component ID. [motion.py](../protein_animator/motion.py) uses declared anchors for proper Kabsch
registration and prepares either paired endpoints or an authored hinge. For a pair,
[morph.py](../protein_animator/morph.py) interpolates per-chain or declared domain rotations, then
relaxes adjacent distances and new short contacts. The catalog contains five pairs: 4MZ9 to 1EYG,
8VAL to 8VAQ, 6QEL to 6QEM, 5FKU to 5FKV and 8OO6 to 8OOY. Its three authored hinges are human
Top1 1A31, gyrase 6RKS and Topo IV 4I3H. Intermediate pair coordinates and hinge timing remain
illustrative rather than measured trajectories.

[synthesis.py](../protein_animator/synthesis.py) draws directional DNA and RNA rails, termini,
growth marks and the moving fork. [replication.py](../protein_animator/replication.py) places the
native SVG poses, uses shared WIDTH and HEIGHT for a 1280 by 640 canvas and shared FPS of 20 for
PNG frames and the bacterial film, writes the 10 fps vector loop and records source, renderer,
role and concrete-pose provenance in `render.json`. It also writes immutable-input-derived,
CA-only `.cif` samples for coordinate motion and records each sample's hash and frame use there.
It blocks editable still names that would overwrite a native pose and gives the selected still to
the SVG fallback and README preview.

[examples/replication/render.py](../examples/replication/render.py) launches the seven bacterial
`CLIPS` and the type IB `COMPANIONS` serially in fresh Python processes. It creates the
112-second, 2,240-frame chaptered MP4 from the bacterial PNG sequences, holding each completed
scene through the loop replay second before the cut to the following chapter. The 18-second,
360-frame type IB companion remains outside that film. The optional close-up builder remains
independent of this seven-clip and companion driver.

## Other animation paths

- [examples/groel_rotation/README.md](../examples/groel_rotation/README.md) covers two
  rotation scripts. Both validate the expanded assembly with
  [groel.py](../protein_animator/groel.py). The course version checks its frames through
  the encoder CLI and uses its own FFmpeg command for a 20-second WebP.
- [examples/atp_synthase_motor/README.md](../examples/atp_synthase_motor/README.md)
  describes how the rotor changes coordinates while the camera stays fixed. The example
  keeps the full structures separate from the cutaway used for display.
- [examples/hexokinase_closure/README.md](../examples/hexokinase_closure/README.md)
  uses ChimeraX to prepare a multi-model PDB trajectory. Glucose remains a separate
  structure. [render_molstar.mjs](../examples/render_molstar.mjs) runs Mol* in Chromium
  through Playwright and saves frames and editable viewer state.

## Testing and verification

[test_oxillustrate_rotation.py](../tests/test_oxillustrate_rotation.py) checks rotation
and framing. [test_encode_loop.py](../tests/test_encode_loop.py) checks frame numbering.
[e2e_encode_alpha.py](../tests/e2e/e2e_encode_alpha.py) exercises real codecs on synthetic
frames. These checks address different questions from a visual inspection or slideshow test.

The [original showcase verification](../examples/showcase/README.md#verification-on-2026-12-23)
records structural selections, visual corrections, decoding and playback for the original twelve
clips. It also records the rebuild with vector defaults and the fresh-render samples.
The [replication series verification](../examples/replication/VERIFICATION.md)
records the series evidence. See [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md)
for the evidence to collect when adapting a builder.

## Extension points

Start with the closest builder. Keep the molecule's omissions, colors, teaching view and
timing there. Add its reviewed input to [inputs.sha256](../examples/showcase/inputs.sha256).
For a classroom molecule, register the builder in [render.py](../examples/showcase/render.py) and
add its PDB ID, title, topic and question to [index.html](../examples/showcase/index.html).
For a capsid, register the builder in [build_capsid_comparison.py](../builders/build_capsid_comparison.py)
and add its teaching prompt to [render_capsids.py](../examples/showcase/render_capsids.py).
See [FILE_STRUCTURE.md](FILE_STRUCTURE.md) for file placement.

## Known gaps

Only the first video played when the original twelve MP4s shared one slide in Impress.
Use one movie per slide. The nine capsids are available together in `capsids.mp4`.
