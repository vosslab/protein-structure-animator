# File structure

## Top-level layout

| Location | What lives here |
| --- | --- |
| [builders/](../builders/) | Runnable scripts and catalogs for classroom animations |
| [protein_animator/](../protein_animator/) | Importable functions for structures, CA motion, cameras, rendering and delivery |
| [examples/](../examples/) | Input manifests, galleries, teaching notes and specialized examples |
| [tools/](../tools/) | Standalone utilities, including [encode_loop.py](../tools/encode_loop.py) |
| [devel/](../devel/) | Maintainer scripts for browser setup and documentation previews |
| [tests/](../tests/) | Repository checks, geometry tests and media checks |
| [docs/](.) | Guides, decisions, verification reports and selected previews |

[source_me.sh](../source_me.sh) sets up Python imports from the checkout root.
[pip_requirements.txt](../pip_requirements.txt) lists the Python dependencies.
[package.json](../package.json) declares the JavaScript dependencies for Mol* and Playwright.

## Example directories

- [examples/showcase/](../examples/showcase/) holds the shared gallery template, downloader, PDB IDs
  and build commands. [CAPSIDS.md](../examples/showcase/CAPSIDS.md) covers the nine
  symmetry tours and their synchronized comparison. [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md)
  is the lattice geometry reference.
  [examples/quaternary/](../examples/quaternary/) holds a separate page for comparing
  hemoglobin with a collagen-like peptide.
- [examples/replication/README.md](../examples/replication/README.md) gives the seven bacterial
  chapters, the type IB companion, optional eight-scene protein close-up reel, structural record
  and series renderer.
  [examples/replication/VERIFICATION.md](../examples/replication/VERIFICATION.md) records the
  series verification.
  [examples/replication/TYPE_IB.md](../examples/replication/TYPE_IB.md) records the human Top1
  mechanism.
  [examples/replication_origin/README.md](../examples/replication_origin/README.md) and
  [examples/replication_fork/README.md](../examples/replication_fork/README.md) retain their
  chapter notes.
- [examples/molecular_motions/README.md](../examples/molecular_motions/README.md) holds the input manifest,
  teaching guide, structure and verification records, and reel driver. Each study has a
  `build_motion_<slug>.py` script in [builders/](../builders/).
- [examples/groel_rotation/](../examples/groel_rotation/) contains the short and course
  rotations and their shared [oxillustrate.json](../examples/groel_rotation/oxillustrate.json).
  Gallery scene defaults live in [views.py](../protein_animator/views.py).
- [examples/atp_synthase_motor/](../examples/atp_synthase_motor/),
  [examples/hexokinase_closure/](../examples/hexokinase_closure/) and
  [examples/appearance_3n0g/](../examples/appearance_3n0g/) each keep their own preparation
  or rendering scripts. [render_molstar.mjs](../examples/render_molstar.mjs) serves the Mol*
  examples.

## Generated artifacts

[.gitignore](../.gitignore) excludes `output/`. The generated browser galleries resolve media
relative to their locations. Keep `showcase/` and `quaternary/` side by side when copying the
full local gallery.

| Path under `output/` | Contents |
| --- | --- |
| `inputs/` | Original RCSB mmCIF downloads, including expanded assemblies where requested |
| `showcase/index.html` | All 21 animations, with symmetry stops and lattice class filters at `#capsids` |
| `showcase/capsids.html` | Standalone nine-capsid gallery, initially paused at the fivefold view |
| `replication_<chapter>/` | One chapter's SVG, stills, native poses, derived CA `.cif` samples, frames, media and record |
| `replication_top1/` | Human Top1 type IB companion, including derived CA samples and render record |
| `replication/replication.mp4` | Seven-chapter bacterial classroom film built from the recorded PNG frames |
| `replication/protein_motion.mp4` | Optional 40-second, 20 fps reel of eight protein-only close-ups |
| `replication/closeups/` | Reel frames, per-role union placements and native coordinate, settings and SVG handoffs |
| `molecular_motions/motions.mp4` | Ten molecular motion studies in a chaptered classroom reel |
| `molecular_motions/<slug>/` | One study's media, composited frames, native exposures and derived selections, crop metadata and receipt |
| `showcase/<ID>/` | Frames, scenes and render records for ten selected structures and nine capsid tours |
| `showcase/capsids/` | Numbered MP4, WebP and GIF loops with matching WebP posters for the individual tours |
| `showcase/capsids.mp4` and `showcase/capsids_poster.webp` | Nine synchronized tours in a 3 x 3 comparison movie, with a still |
| `quaternary/index.html` | Two-structure comparison |
| `quaternary/2HHB/` and `quaternary/1BKV/` | Two builds rendered directly from the deposits |
| `biochem_groel/` | Separate 20-second course rotation |

All 21 builds keep `frames/`, `scenes/` and `render.json` in the directory named for the PDB ID.
The original twelve also keep `poster.webp`, `animation.mp4`, `animation.webp` and `animation.gif`
there. The ten selected structures in `showcase/<ID>/` include a generated `selected.cif`.

## Documentation media

[docs/animations/](animations/) holds the [DNA replication](animations/REPLICATION.md),
[molecular motion](animations/MOTIONS.md), [virus capsids](animations/CAPSIDS.md),
[molecular structures](animations/STRUCTURES.md) and [molecular machines](animations/MACHINES.md)
galleries, with preview loops and reduced-motion posters.
[capture_motion_studies.py](../devel/capture_motion_studies.py) refreshes the study pairs in
`docs/animations/motions/` from local renders; [MOTIONS.md](animations/MOTIONS.md) documents
the gallery.
[docs/animations/capsids/](animations/capsids/) holds the numbered capsid pairs and
`capsid_comparison_demo.webp` with `capsid_comparison_poster.webp`.
[capture_readme_visuals.py](../devel/capture_readme_visuals.py) refreshes these assets
from local renders. [docs/screenshots/](screenshots/) holds captures of the gallery interface.
[docs/figures/](figures/) holds teaching plates and composites.
[capture_capsid_plates.py](../devel/capture_capsid_plates.py) rebuilds
the capsid axis, handedness and trimer figures from native scenes and SVG annotations.
[capture_capsid_walks.py](../devel/capture_capsid_walks.py) adds lattice walks to the
nine twofold views. The [capsid figure methods](figures/capsid_plates/README.md)
document both capture commands. The 3N0G stills live beside their
[example](../examples/appearance_3n0g/).

## Where to add work

- Start a new example in [builders/](../builders/) using the
  [animation builder recipes](tools/ANIMATION_BUILDERS.md). Keep shared functions
  in [protein_animator/](../protein_animator/).
- Add reviewed PDB IDs to the example's input manifest. For the rotating views and symmetry
  tours, use [showcase/inputs.txt](../examples/showcase/inputs.txt) and record selections in
  [showcase/README.md](../examples/showcase/README.md) or [CAPSIDS.md](../examples/showcase/CAPSIDS.md).
  For the motion studies, use [molecular_motions/inputs.txt](../examples/molecular_motions/inputs.txt)
  and [molecular_motions/STRUCTURES.md](../examples/molecular_motions/STRUCTURES.md).
- Keep one-time checks in `output/` or `tests/_temp/`. Use [PYTEST_STYLE.md](PYTEST_STYLE.md)
  to decide what belongs in [tests/](../tests/).

## Documentation map

Start at the [animation highlights](../README.md#animation-highlights) for previews and a
first render. Follow [INSTALL.md](INSTALL.md) for prerequisites, [USAGE.md](USAGE.md)
for commands and [TOOLS.md](TOOLS.md) for renderer guides.
[ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) explains what to verify.
[active_plans/reports/](active_plans/reports/) holds the detailed records for earlier examples.
