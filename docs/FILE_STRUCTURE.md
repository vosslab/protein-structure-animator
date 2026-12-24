# File structure

## Top-level layout

| Location | What lives here |
| --- | --- |
| [builders/](../builders/) | Runnable Python scripts for individual animations and their compilations |
| [protein_animator/](../protein_animator/) | Importable functions for structures, CA motion, cameras, rendering and delivery |
| [examples/](../examples/) | Input manifests, galleries, teaching notes and specialized examples |
| [tools/](../tools/) | Standalone utilities, including [encode_loop.py](../tools/encode_loop.py) |
| [devel/](../devel/) | Maintainer scripts for browser setup and README previews |
| [tests/](../tests/) | Repository checks, geometry tests and media checks |
| [docs/](.) | Guides, decisions, verification reports and selected previews |

[source_me.sh](../source_me.sh) sets up Python imports from the checkout root.
[pip_requirements.txt](../pip_requirements.txt) lists the Python dependencies.
[package.json](../package.json) declares the JavaScript dependencies for Mol* and Playwright.

## Example directories

- [examples/showcase/](../examples/showcase/) holds the shared gallery template, downloader, hashes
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
- [examples/groel_rotation/](../examples/groel_rotation/) contains the short and course
  rotations. Its [oxillustrate.json](../examples/groel_rotation/oxillustrate.json) also
  supplies the starting scene for the 21 individual gallery builds.
- [examples/atp_synthase_motor/](../examples/atp_synthase_motor/),
  [examples/hexokinase_closure/](../examples/hexokinase_closure/) and
  [examples/appearance_3n0g/](../examples/appearance_3n0g/) each keep their own preparation
  or rendering scripts. [render_molstar.mjs](../examples/render_molstar.mjs) serves the Mol*
  examples.

## Generated artifacts

[.gitignore](../.gitignore) excludes `output/`. The gallery pages resolve media relative
to their locations. Keep `showcase/` and `quaternary/` side by side when copying the full gallery.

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
| `showcase/<ID>/` | Ten builds with a generated `selected.cif` and nine capsid tours rendered directly from original mmCIF inputs |
| `showcase/capsids.mp4` and `showcase/capsids_poster.webp` | Nine synchronized tours in a 3 x 3 comparison movie, with a still |
| `quaternary/index.html` | Two-structure comparison |
| `quaternary/2HHB/` and `quaternary/1BKV/` | Two builds rendered directly from the deposits |
| `biochem_groel/` | Separate 20-second course rotation |

Each of the 21 individual gallery builds contains `frames/`, `scenes/`, `render.json`,
`poster.webp`, `animation.mp4`, `animation.webp` and `animation.gif`. The README loads
loops and reduced-motion stills from [screenshots/](screenshots/) for the
[original twelve](../README.md#twelve-structures-in-motion) and the
[capsid gallery](../README.md#icosahedral-virus-capsids).
[capture_readme_visuals.py](../devel/capture_readme_visuals.py) refreshes these assets
from local frames. [capture_capsid_plates.py](../devel/capture_capsid_plates.py) rebuilds
the capsid axis, handedness and trimer figures from native scenes and SVG annotations.
[capture_capsid_walks.py](../devel/capture_capsid_walks.py) adds lattice walks to the
nine twofold views. The [capsid figure methods](figures/capsid_plates/README.md)
document both capture commands. The 3N0G stills live beside their
[example](../examples/appearance_3n0g/).

## Where to add work

- Start a new molecule beside [build_trypsin.py](../builders/build_trypsin.py).
  Keep shared functions in [protein_animator/](../protein_animator/). See
  [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) for the call sequence.
- Add the source hash to [inputs.sha256](../examples/showcase/inputs.sha256) and record
  selections in [showcase/README.md](../examples/showcase/README.md) or
  [CAPSIDS.md](../examples/showcase/CAPSIDS.md).
- Keep one-time checks in `output/` or `tests/_temp/`. Use [PYTEST_STYLE.md](PYTEST_STYLE.md)
  to decide what belongs in [tests/](../tests/).

## Documentation map

Start at [README.md](../README.md) for previews and a first render. Follow
[INSTALL.md](INSTALL.md) for prerequisites, [USAGE.md](USAGE.md) for commands and
[TOOLS.md](TOOLS.md) for renderer guides. [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md)
explains what to verify. [active_plans/reports/](active_plans/reports/) holds the detailed
records for earlier examples.
