# protein-structure-animator

Biology instructors can turn published molecular structures into looping animations for slides.
Each example explains what moves, from a change in viewpoint to a motor turning inside a cutaway.

**How much of a bound ligand can you see?** In the [trypsin preview](examples/showcase/README.md#look-inside-a-pocket),
the camera moves while pink benzamidine stays in its pocket. [Render it yourself](#quick-start)
or see all twelve structures side by side in [examples/showcase/README.md](examples/showcase/README.md).

<!-- screenshots:begin (managed by screenshot-docs) -->
## Animation gallery

### ATP synthase: see the motor

<a href="examples/atp_synthase_motor/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/atp_synthase_motor_poster.webp">
    <img src="docs/screenshots/atp_synthase_motor.webp" width="360"
      alt="Rust Goodsell ATP synthase rotor turns inside a fixed stator cutaway across a membrane">
  </picture>
</a>

ATP synthase couples rotation to ATP production. This authored Rust Goodsell
illustration turns the rotor against a fixed stator; a cutaway exposes the shaft. The camera stays
fixed. It illustrates neither measured kinetics, validated steric motion nor the full reaction.
Try: "Turn the ATP synthase rotor inside a fixed stator, exposing the shaft through a cutaway."
Reproduce: [examples/atp_synthase_motor/README.md](examples/atp_synthase_motor/README.md) |
[Transparent WebP](docs/screenshots/atp_synthase_motor.webp) |
[Static poster](docs/screenshots/atp_synthase_motor_poster.webp).

### GroEL: see the assembly

<a href="examples/groel_rotation/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/groel_rotation_alpha_poster.webp">
    <img src="docs/screenshots/groel_rotation_alpha.webp" width="640"
      alt="Rust Goodsell view rotates the complete fourteen-subunit GroEL assembly">
  </picture>
</a>

The complete fourteen-subunit chaperonin provides a compartment for protein folding. This Rust
Goodsell loop changes viewpoint only; it shows neither GroES nor a folding cycle.
Try: "Rotate the complete GroEL assembly once, keeping its chain colors and a transparent background."
Reproduce: [examples/groel_rotation/README.md](examples/groel_rotation/README.md) |
[Transparent WebP](docs/screenshots/groel_rotation_alpha.webp) |
[Static poster](docs/screenshots/groel_rotation_alpha_poster.webp).

### Hexokinase: see the closure

<a href="examples/hexokinase_closure/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/hexokinase_closure_alpha_poster.webp">
    <img src="docs/screenshots/hexokinase_closure_alpha.webp" width="360"
      alt="Mol* transparent hexokinase surface closes and reopens around fixed magenta glucose">
  </picture>
</a>

Hexokinase's lobes close around glucose: a teaching illustration of induced fit. This Mol* loop
interpolates experimental protein endpoints around a fixed, staged glucose
pose; it is not a measured binding path or a catalytic cycle.
Try: "Show hexokinase closing and reopening, with glucose visible through the surface."
Reproduce: [examples/hexokinase_closure/README.md](examples/hexokinase_closure/README.md) |
[Transparent WebP](docs/screenshots/hexokinase_closure_alpha.webp) |
[Static poster](docs/screenshots/hexokinase_closure_alpha_poster.webp).

All three transparent previews loop continuously over five seconds. Reduced-motion preferences
select matching static posters; the poster links also work independently. Each clip keeps one
fixed canvas and protein scale through the complete motion.

### Appearance options

These **static 3N0G stills** compare representation choices for the same isoprene synthase example.
Choose spheres for atom detail or a smooth surface for overall shape.

<p>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/oxillustrate_preview.webp" width="240"
    alt="Rust oxillustrate: canonical Goodsell atom spheres"></a>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/molstar_spacefill.webp" width="240"
    alt="Mol*: illustrated atom spheres"></a>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/molstar_surface.webp" width="240"
    alt="Mol*: smooth molecular surface"></a>
</p>

In order: **Rust oxillustrate spheres** (canonical Goodsell), **Mol\* spheres**,
**Mol\* smooth surface**. Blue protein, contrasting ligand and magnesium retain the example palette.

Reproduce: [examples/appearance_3n0g/README.md](examples/appearance_3n0g/README.md).
<!-- screenshots:end -->

The three README loops use 12 fps. See the [gallery capture record](docs/active_plans/reports/atp_synthase_gallery.md)
for the framing and timing of these previews. The classroom gallery below uses longer clips.

## Quick start

Render one ten-second clip with [builders/build_trypsin.py](builders/build_trypsin.py).
You need a Git checkout of this project, Bash, Python 3 with pip, curl, shasum, FFmpeg and
a separate checkout of `goodsell-oxillustrate-rs`. Building the renderer requires Rust and Cargo.
See [docs/INSTALL.md](docs/INSTALL.md) for setup or to use an existing executable.

Run from the repository root in Bash. Set `renderer_dir` to the location of the Rust checkout.
The download script fetches missing structures for all twelve builders and checks their hashes.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --manifest-path "$renderer_dir/Cargo.toml"
illustrate="$renderer_dir/target/release/illustrate"
source source_me.sh && python3 -m pip install -r pip_requirements.txt
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. Watch the pink ligand stay in the pocket as the
blue protein turns. The coordinates stay fixed throughout the 160 frames. For a colored slide
background, use the transparent `animation.webp` or `poster.webp` in the same folder.
The MP4 and GIF have white backgrounds.

## Build the classroom gallery

Each script in [builders/](builders/) chooses one molecule's atoms, colors and motion.
The shared library in [protein_animator/](protein_animator/) handles framing, rendering
and encoding. In the same Bash session, run all twelve in sequence.

```bash
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html` in a browser. Filter by topic, pause the group or enlarge
one molecule. Keep `output/quaternary/` beside `output/showcase/` because the gallery loads
two clips from it. The pair also has a separate comparison at `output/quaternary/index.html`.

- **Count chains.** Follow one color through a collagen-like triple helix and compare it with
  hemoglobin's four chains in [examples/quaternary/README.md](examples/quaternary/README.md).
- **Explore a pocket.** Compare trypsin, lysozyme and myoglobin as the camera rocks around
  a selected site.
- **Trace a strand.** Compare a DNA duplex with DNA wrapped around histones, then find the
  pink anticodon and gold CCA end on folded tRNA.
- **Inspect a single chain.** Look for ubiquitin's tail, the outline of GFP or exposed sulfur
  atoms in crambin.

These views show fixed structures at independent scales. The
[collection verification](examples/showcase/README.md#verification-on-2026-12-23) covers Chrome
playback. Test the clips in your presentation software before class. Earlier GroEL and ATP
synthase MP4s played in Impress, while an animated WebP inserted as an image appeared blank
in an earlier test. See [docs/tools/MEDIA.md](docs/tools/MEDIA.md).

## Choose a workflow

| Goal | Guide |
| --- | --- |
| Run one builder, find its files or change the camera | [docs/USAGE.md](docs/USAGE.md) |
| Choose a renderer or prepare a trajectory | [docs/TOOLS.md](docs/TOOLS.md) |
| Check molecular interpretation, coordinates and playback | [docs/ANIMATION_GUIDANCE.md](docs/ANIMATION_GUIDANCE.md) |
| Follow a structure from input to encoded media | [docs/CODE_ARCHITECTURE.md](docs/CODE_ARCHITECTURE.md) |
| Find scripts, templates and generated files | [docs/FILE_STRUCTURE.md](docs/FILE_STRUCTURE.md) |

The native Rust renderer supplies Goodsell-style spheres. Mol* supplies smooth surfaces and
interactive views. The original examples have their own commands and scientific limits.

- [examples/groel_rotation/README.md](examples/groel_rotation/README.md) covers the complete
  fourteen-chain assembly and the slower, twenty-second biochemistry turn.
- [examples/atp_synthase_motor/README.md](examples/atp_synthase_motor/README.md) explains the
  fixed camera, membrane and cutaway. The staged rotor can overlap the frozen head.
- [examples/hexokinase_closure/README.md](examples/hexokinase_closure/README.md) describes
  ChimeraX interpolation and the short contact with staged glucose in the open structure.
- [examples/appearance_3n0g/README.md](examples/appearance_3n0g/README.md) compares the Rust
  still with Mol* and the historical Fortran illustration.

## Licenses and project notes

Project source code uses [LICENSE.LGPL-3.0](LICENSE.LGPL-3.0). Documentation, example materials
and generated previews use [LICENSE.CC-BY-4.0](LICENSE.CC-BY-4.0). The external Rust renderer
is AGPL-3.0-only and Mol* is MIT licensed. ChimeraX has separate commercial and noncommercial
terms. External applications and structural data retain their own licenses.

See [docs/HUMAN_GUIDANCE.md](docs/HUMAN_GUIDANCE.md) for teaching priorities,
[docs/DESIGN_DECISIONS.md](docs/DESIGN_DECISIONS.md) for design choices and
[docs/CHANGELOG.md](docs/CHANGELOG.md) for changes.
