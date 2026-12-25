# Code architecture

Each runnable script in [builders/](../builders/) chooses its structures, colors and motion.
Shared rendering and delivery live in [protein_animator/](../protein_animator/). The
[animation builder recipes](tools/ANIMATION_BUILDERS.md) show how to adapt these paths.

## Major components

- [source_me.sh](../source_me.sh) puts the checkout root on `PYTHONPATH`.
  [cli.py](../protein_animator/cli.py) resolves `--illustrate`.
- [molecule_catalog.py](../builders/molecule_catalog.py) orders the classroom builds and
  supplies card text and preview settings. Each entry shares its builder's `CLIP` so rendering,
  gallery cards and preview capture use the same destination. The individual scripts and the
  [showcase driver](../examples/showcase/render.py) call the same `build(binary)` functions.
  The driver also builds the capsids and their comparison, publishes the offline galleries and
  copies the quaternary page.
- [capture_readme_visuals.py](../devel/capture_readme_visuals.py) samples rendered media to make
  the WebP loops and stills for the topical galleries. The README highlights use those same files.
- [inputs.py](../protein_animator/inputs.py) handles the download commands and checks deposits.
  The downloads and the GroEL and ATP builders share `read_assembly` checks for 1OEL and 8DBU.
  When both mmCIF identity fields are `XXXX`, the check compares the assembly remapping's
  polymer entity and original author chain pairs with the accessioned companion deposit.
- In [structures.py](../protein_animator/structures.py), `Clip` ties a PDB ID (`code`) to an
  `output_directory`. An optional `name` appends a suffix to that directory for another lesson
  from the same input. `Clip.load()` uses Biopython to select model 1 atom rows and coordinates
  into a `Structure` with its input and output paths. `require_component`, `require_positions`
  and `require_chains` check teaching features against the selected rows.
- [native.py](../protein_animator/native.py) shares `fixed_pose` and `render_frame` across
  the classroom views and both GroEL rotations. The module owns the 640 x 640 canvas,
  30-pixel framing margin and bounding-sphere math. Its helpers place a fixed molecular origin,
  save the native scene and restore cropped PNGs at their recorded positions.
- [svg.py](../protein_animator/svg.py) places native SVG proteins by a molecular pivot, builds
  vector loops and rasterizes complete illustrations using `rsvg-convert`.
- [delivery.py](../protein_animator/delivery.py) calls the standalone
  [loop encoder](../tools/encode_loop.py) for PNG sequence checks, media and posters.
  Its helpers withdraw the previous completion record before replacing outputs, remove surplus
  numbered files after rendering and publish a new record after validation and encoding.
  The bacterial film, protein-only reel and molecular motion reel use `chapter_schedule` and
  `encode_chaptered` to place chapter markers and keyframes at the chapter starts.

## Data flow through trypsin

1. [download_inputs.sh](../examples/showcase/download_inputs.sh) fetches missing mmCIF files for
   the IDs in [inputs.txt](../examples/showcase/inputs.txt).
   [build_trypsin.py](../builders/build_trypsin.py) declares `CLIP = structures.Clip('3PTB')`.
   `CLIP.load()` requests `output/inputs/3PTB.cif` and `CLIP.output_directory` points to
   `output/showcase/3PTB/`.
2. `CLIP.load()` selects model 1 in memory and drops waters and zero-occupancy rows.
   The builder checks for benzamidine and calcium among the selected rows and offsets the
   camera by 26 degrees from the angle facing benzamidine. `orbit` produces 160 poses with a
   22-degree swing to either side. The atoms stay fixed. A failed site check leaves any completed
   build available.
3. In [views.py](../protein_animator/views.py), `render_views` calls
   `Structure.prepare_native_input` before rendering. For trypsin, this withdraws the completion
   record, compares every selected field against the temporary mmCIF on readback and atomically
   installs `output/showcase/3PTB/selected.cif`. For hemoglobin and collagen, `direct=True` uses
   the original deposit after checking its hash and applies residue omissions in the scene rules.
4. `render_views` applies the atom rules and camera angles with transparent gallery defaults.
   It conservatively bounds the sphere radii from both native defaults and the paint rules,
   including reveal exposures. All poses share one origin, scale and depth. Each rotation has
   determinant +1, preserving handedness.
5. Rust exports a trimmed PNG for each pose. The library pastes it at the recorded crop origin
   on a 640 x 640 transparent canvas. One padded crop across all frames sets the final size
   and keeps the pivot in place.
6. The library checks that the native input and renderer hashes stay stable during rendering,
   then encodes 160 frames at 16 fps. `render.json` records the hashes, selection, crop,
   dimensions and timing. `deposit_id` and `deposit_sha256` identify the original mmCIF.
   For trypsin, `source` is the hash of the `selected.cif` handed to the renderer.

## Revealing a buried feature

A `View` holds camera angles and atom rules. [build_dna.py](../builders/build_dna.py) moves
a pink highlight along the fixed helix while the camera turns. `return_views` eases between
authored camera angles and back. Myoglobin uses it to show the heme pocket, and the
nucleosome uses it to tip into profile.

[build_gfp.py](../builders/build_gfp.py) uses `reveal` to pulse in a second exposure of
residues 57-74. Both exposures use the same origin, angle and scale.
[views.py](../protein_animator/views.py) restores the layers to the native canvas before
blending with premultiplied alpha. Myoglobin and crambin also use `reveal`. Triose phosphate
isomerase varies each frame's focus to fade between its two subunits.

## Building the capsid comparison

Each capsid builder declares a `CAPSID` with deposited label chains, colors, sphere radius,
teaching prompt and lattice steps. The reviewed `h` and `k` steps determine the triangulation
number and lattice class. `COMPARISON` in [capsid_catalog.py](../builders/capsid_catalog.py)
orders the nine capsids used by the lecture slide and the lattice-walk plate. The plate
reads the corresponding records in [walks.json](figures/capsid_plates/walks.json).
`CAPSIDS` starts with the same nine and supplies the individual tour builds, gallery cards
and preview captures.

[capsid_shell.py](../protein_animator/capsid_shell.py) uses the deposited assembly operations
to find the center and framing radius. `Shell.copy_centers` stores the assembly-space C-alpha
centroid by label chain and operation ID. [icosahedral.py](../protein_animator/icosahedral.py)
derives adjacent fivefold, twofold and threefold views from the rotations.
The shared [Tour](../protein_animator/tour.py) samples holds and turns across 240 frames at 20 fps.
[capsids.py](../protein_animator/capsids.py) calls `render_framed_views` with polymer C-alpha rules
for native assembly 1 expansion in model 1. The shell loader records the original mmCIF hash
while deriving the geometry. The renderer checks it before replacing the completion record or
frames and checks it again before publishing the new record.
`Capsid.media_path` supplies the file stem for encoding, offline galleries and WebP previews.

The [comparison builder](../builders/build_capsid_comparison.py) calls
`capsids.read_completed_tour` to check triangulation, timing, symmetry stops and crop bounds.
It uses each saved crop origin to center the camera pivot in a 3 x 3 grid and takes its axis cues
from the shared tour. [render_capsids.py](../examples/showcase/render_capsids.py) supplies the same
stop times and lattice data to the gallery template.
[CAPSIDS.md](../examples/showcase/CAPSIDS.md#build-the-comparison) gives the build commands.

The [capsid figure methods](figures/capsid_plates/README.md) cover the optional plate and walk
scripts. The lattice walks reuse `capsids.read_completed_tour` and `Shell.copy_centers`
to mark the saved twofold views.

## Composing the replication animations

The seven bacterial builders stage origin opening, fork opening, priming, leading-strand
extension, lagging-strand synthesis, maturation and termination. The eighth stages human
Top1 nicking, controlled swivel and resealing from 1A31. Each builder declares a
`replication.Chapter` with a timed scene function, duration, SVG metadata, named stills in
seconds and a poster choice.

[type_ii_gate.py](../protein_animator/type_ii_gate.py) draws staggered backbone cuts, duplex
passage and resealing for both *E. coli* gyrase and Topo IV. [gyrase.py](../protein_animator/gyrase.py)
supplies the fork's eight-second cutaway. The termination builder maps the gate motion onto its own
timeline. [synthesis.py](../protein_animator/synthesis.py) draws directional DNA and RNA rails,
termini, growth marks and the moving fork.

[replication_proteins.py](../protein_animator/replication_proteins.py) maps each protein role
to reviewed author chains, an optional asymmetric-unit choice, colors, pivot and camera.
[motion_sites.py](../protein_animator/motion_sites.py) selects first-model polymer C-alpha sites,
resolves alternate conformers and matches paired sites by author chain, label sequence ID and
component ID. [motion.py](../protein_animator/motion.py) uses declared anchors for proper
Kabsch registration and prepares paired endpoints or an authored hinge.
[morph.py](../protein_animator/morph.py) interpolates per-chain or domain rotations for paired
endpoints, then relaxes adjacent distances and new short contacts. See the
[structural record](../examples/replication/STRUCTURES.md) for the five pairs and three hinges.

In [replication.py](../protein_animator/replication.py), `Chapter.build` applies the replay
fade and SVG wrapper and writes 20 fps PNGs on a 1280 x 640 canvas. It samples a 10 fps vector
loop and uses the selected still for the SVG fallback and WebP poster. It records that source
frame for the gallery still.
`Protein` retains native poses and derived C-alpha `.cif` samples, with hashes and
sample frame use in `render.json`.

The [series driver](../examples/replication/render.py) launches the seven bacterial chapters
and type IB companion serially in fresh Python processes. It encodes the 112-second bacterial
film from the first seven chapters, holding each completed scene through the loop's replay
second. The 18-second human Top1 clip has its own delivery. The optional
[close-up builder](../builders/build_replication_closeups.py) uses the same motion registry and
chapter encoder. It frames each of its eight roles with a whole-motion union box and writes
`output/replication/protein_motion.mp4`.

## Building a molecular motion study

Each `build_motion_<slug>.py` script selects atoms, matches anchors and authors the teaching
cues for one study. [landmarks.py](../protein_animator/landmarks.py) reads source identities,
writes derived coordinate selections and provides `fit(mobile, *, moving_anchors, fixed_anchors)`.
`Registration` returns the aligned atoms, proper rotation, translation and anchor RMSD. The
builder owns the correspondence and decides whether to supply an interpolated state between
the fixed experimental poses in [study.py](../protein_animator/study.py).

[study_projection.py](../protein_animator/study_projection.py) fits the overview and inset
independently across their full pose sets and restores native base and focus exposures using
the recorded crop origins. [study_art.py](../protein_animator/study_art.py) uses those same
projections for the drawn annotation and composites the panels in RGBA.
[study_delivery.py](../protein_animator/study_delivery.py) owns the shared timeline, encodes media
and records cameras, poses, phases and input hashes. The
[reel driver](../examples/molecular_motions/render.py) runs the builders in
[motion_catalog.py](../builders/motion_catalog.py) order in fresh processes, then uses the completed
receipts and frames to assemble the reel. The reviewed selections and scientific limits are in
[STRUCTURES.md](../examples/molecular_motions/STRUCTURES.md).

## Other animation paths

- The two [GroEL rotations](../examples/groel_rotation/README.md) call `groel.render_rotation`
  to check and render model 1 of the expanded assembly. They share the GroEL
  [scene settings](../examples/groel_rotation/oxillustrate.json). The course version checks
  the PNG sequence and encodes 500 frames at 25 fps. The machines gallery pairs a sampled
  384 x 384 white-background course preview with the five-second alpha preview.
  [MACHINES.md](animations/MACHINES.md)
- The [ATP synthase example](../examples/atp_synthase_motor/README.md) changes rotor coordinates
  under a fixed camera. It checks the expected 8DBU chain groups and ring geometry and fits
  a right-handed basis from the c-ring, F1 head and subunit a. The script checks the input hash
  from preparation before rendering. It withdraws the frame receipt before replacing preparation
  or frames and records `rendered_indices` after a successful render request.
- The [hexokinase example](../examples/hexokinase_closure/README.md) uses ChimeraX to prepare a
  multi-model PDB trajectory and keeps glucose in a separate structure.
  [render_molstar.mjs](../examples/render_molstar.mjs) uses Mol* in Chromium through Playwright
  to save frames and editable viewer state.

## Testing and verification

[test_oxillustrate_rotation.py](../tests/test_oxillustrate_rotation.py) checks rotation and
framing. [test_inputs.py](../tests/test_inputs.py) checks deposit revisions and swapped anonymous
assemblies. [test_structures.py](../tests/test_structures.py) checks that incompatible teaching-site
selections preserve prior outputs. [test_encode_loop.py](../tests/test_encode_loop.py) checks the
exact frame sequence, including indices above `999`.
[e2e_encode_alpha.py](../tests/e2e/e2e_encode_alpha.py) exercises codecs on synthetic frames.

The [showcase verification](../examples/showcase/README.md#verification-on-2026-12-23)
records structural selections, visual corrections, decoding, playback and fresh-render samples
for the classroom clips. The [replication series verification](../examples/replication/VERIFICATION.md)
and [molecular motion verification](../examples/molecular_motions/VERIFICATION.md) record the
chapter evidence. Follow [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) when adapting a builder.

## Extension points

Keep the new example's omissions, colors, camera and teaching sequence in its builder. Add any
new deposit's reviewed PDB ID to the [example's input manifest](FILE_STRUCTURE.md#where-to-add-work).
For a second lesson from a known deposit, choose a distinct clip name and gallery preview stem.
For a rotating classroom molecule, add the builder's `CLIP`, `build` function and card to
[molecule_catalog.py](../builders/molecule_catalog.py). For a capsid, keep the prompt in the
builder's `CAPSID`. Import a gallery-only declaration in
[capsid_catalog.py](../builders/capsid_catalog.py) and append it with `CAPSIDS = COMPARISON + (NEW,)`.
For a motion study included in the reel, add the builder's slug in teaching order to
[motion_catalog.py](../builders/motion_catalog.py).
