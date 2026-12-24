# protein-structure-animator

Biology instructors can turn published molecular structures into looping animations for slides.
Watch a replication fork open, trace the base pairs in DNA or look inside a turning molecular motor.

<!-- screenshots:begin (managed by screenshot-docs) -->

## Opening a DNA replication fork

How can helicase keep opening DNA when each turn adds strain ahead of the fork?

<a href="docs/screenshots/replication_fork_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/replication_fork_poster.webp">
    <img src="docs/screenshots/replication_fork_demo.webp" width="896"
      alt="Gold helicase separates DNA as purple topoisomerase relieves extra twist ahead. The bracket narrows and widens while the fork advances.">
  </picture>
</a>

Watch both enzymes work in this 14-second schematic. Gold helicase separates the strands.
Purple topoisomerase relieves strain ahead of the moving fork. The bracket spans one turn.
Its dashed end marks the original width.

[Build the animated SVG and slide video](examples/replication_fork/README.md) |
[See the builder](builders/build_replication_fork.py) |
[View both enzymes in a still](docs/screenshots/replication_fork_poster.webp)

## Twelve structures in motion

Select a name to see its builder or a molecule to open its loop.
[Render trypsin](#quick-start) or [browse the stills](docs/screenshots/showcase_overview.webp).

### Follow DNA and RNA

Watch the nucleosome tip on edge. Then find the pink anticodon and the gold CCA end on tRNA.

<table>
  <tr>
    <th width="288"><a href="builders/build_dna.py">B-DNA</a><br>1BNA</th>
    <th width="288"><a href="builders/build_nucleosome.py">Nucleo&shy;some</a><br>1AOI</th>
    <th width="288"><a href="builders/build_trna.py">tRNA</a><br>1EHZ</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/screenshots/dna_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/dna_poster.webp">
          <img src="docs/screenshots/dna_demo.webp" alt="A pink band traces base pairs along the DNA helix">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/nucleosome_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/nucleosome_poster.webp">
          <img src="docs/screenshots/nucleosome_demo.webp" alt="The nucleosome tips from a face-on view to show two arcs of orange and gold DNA in profile">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/trna_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/trna_poster.webp">
          <img src="docs/screenshots/trna_demo.webp" alt="Folded tRNA rocks between a broad L and a narrow profile with two colored tips">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Pink traces base pairs.</td>
    <td align="center">DNA wraps around eight histones.</td>
    <td align="center">Two sites lie at opposite tips.</td>
  </tr>
</table>

### Look inside a pocket

Pink marks bound benzamidine in trypsin. In lysozyme it marks part of the protein itself.
Watch the blue shell of myoglobin fade until you can see the face of the heme.

<table>
  <tr>
    <th width="288"><a href="builders/build_trypsin.py">Trypsin</a><br>3PTB</th>
    <th width="288"><a href="builders/build_lysozyme.py">Lyso&shy;zyme</a><br>1LYZ</th>
    <th width="288"><a href="builders/build_myoglobin.py">Myo&shy;globin</a><br>1MBN</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/screenshots/trypsin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/trypsin_poster.webp">
          <img src="docs/screenshots/trypsin_demo.webp" alt="Blue trypsin rocks around pink benzamidine lodged in its pocket">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/lysozyme_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/lysozyme_poster.webp">
          <img src="docs/screenshots/lysozyme_demo.webp" alt="A tilted view of a teal cleft reveals pink Glu35 and gold Asp52">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/myoglobin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/myoglobin_poster.webp">
          <img src="docs/screenshots/myoglobin_demo.webp" alt="Blue globin fades to reveal the face of a burgundy heme and its gold iron atom">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">A bound ligand in pink</td>
    <td align="center">Glu35 in pink, Asp52 in gold</td>
    <td align="center">Heme iron in gold</td>
  </tr>
</table>

### Count the chains

Triose phosphate isomerase (TIM) fades one subunit at a time. In the triple helix, pink
marks hydroxyproline. As hemoglobin turns, look for the burgundy hemes.

<table>
  <tr>
    <th width="288"><a href="builders/build_isomerase.py">TIM dimer</a><br>1TIM</th>
    <th width="288"><a href="builders/build_collagen.py">Collagen model</a><br>1BKV</th>
    <th width="288"><a href="builders/build_hemoglobin.py">Hemo&shy;globin</a><br>2HHB</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/screenshots/isomerase_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/isomerase_poster.webp">
          <img src="docs/screenshots/isomerase_demo.webp" alt="Teal and violet copies of triose phosphate isomerase fade in turn, exposing their interface">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/collagen_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/collagen_poster.webp">
          <img src="docs/screenshots/collagen_demo.webp" alt="Three chains wind around one axis as hydroxyprolines turn pink">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/hemoglobin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/hemoglobin_poster.webp">
          <img src="docs/screenshots/hemoglobin_demo.webp" alt="Four globin chains rotate to bring burgundy hemes into view">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Two copies of one chain</td>
    <td align="center">Three chains in a helix</td>
    <td align="center">Two alpha and two beta chains</td>
  </tr>
</table>

### Trace a single chain

Follow the teal highlight along ubiquitin. Look through the barrel of green fluorescent
protein (GFP). In crambin, count the disulfides when the sulfur pairs come into view.

<table>
  <tr>
    <th width="288"><a href="builders/build_ubiquitin.py">Ubiquitin</a><br>1UBQ</th>
    <th width="288"><a href="builders/build_gfp.py">GFP</a><br>1GFL</th>
    <th width="288"><a href="builders/build_crambin.py">Crambin</a><br>1CRN</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/screenshots/ubiquitin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/ubiquitin_poster.webp">
          <img src="docs/screenshots/ubiquitin_demo.webp" alt="Teal color advances across folded ubiquitin toward a gold tail">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/gfp_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/gfp_poster.webp">
          <img src="docs/screenshots/gfp_demo.webp" alt="The green fluorescent protein barrel turns transparent around a gold segment with pink residues 65 to 67">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/screenshots/crambin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/screenshots/crambin_poster.webp">
          <img src="docs/screenshots/crambin_demo.webp" alt="Three colored pairs of sulfur atoms turn inside a translucent violet protein">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Gold tail (71-76)</td>
    <td align="center">Residues 65-67 in pink</td>
    <td align="center">One color per sulfur pair</td>
  </tr>
</table>

All twelve structures keep their original coordinates. The camera, color and opacity change.
Each molecule has its own scale. The loops show neither chemical reactions nor measured kinetics.
[Teaching questions and PDB sources](examples/showcase/README.md#teaching-questions-and-selections)
give the selections behind each view.

## What actually moves?

Compare a staged motor, a change of viewpoint and a protein shape change. Each five-second
loop links to its recipe.

### ATP synthase motor

<a href="examples/atp_synthase_motor/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/atp_synthase_motor_poster.webp">
    <img src="docs/screenshots/atp_synthase_motor.webp" width="360"
      alt="Rust Goodsell ATP synthase rotor turns inside a fixed stator cutaway across a membrane">
  </picture>
</a>

The rotor turns against a fixed stator. A cutaway exposes the shaft while the camera stays
still. The rotor can overlap the frozen head. This staged illustration does not predict the
rate of ATP production.

> "Turn the ATP synthase rotor inside a fixed stator, exposing the shaft through a cutaway."

[examples/atp_synthase_motor/README.md](examples/atp_synthase_motor/README.md) |
[Transparent WebP](docs/screenshots/atp_synthase_motor.webp) |
[Static poster](docs/screenshots/atp_synthase_motor_poster.webp).

### GroEL assembly

<a href="examples/groel_rotation/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/groel_rotation_alpha_poster.webp">
    <img src="docs/screenshots/groel_rotation_alpha.webp" width="640"
      alt="Rust Goodsell view rotates the complete fourteen-subunit GroEL assembly">
  </picture>
</a>

The camera circles all fourteen GroEL subunits. The two rings stay fixed relative to each
other. This view shows the folding compartment without GroES or a folding cycle.

> "Rotate the complete GroEL assembly once, keeping its chain colors and a transparent background."

[examples/groel_rotation/README.md](examples/groel_rotation/README.md) |
[Transparent WebP](docs/screenshots/groel_rotation_alpha.webp) |
[Static poster](docs/screenshots/groel_rotation_alpha_poster.webp).

### Hexokinase closure

<a href="examples/hexokinase_closure/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/screenshots/hexokinase_closure_alpha_poster.webp">
    <img src="docs/screenshots/hexokinase_closure_alpha.webp" width="360"
      alt="Mol* transparent hexokinase surface closes and reopens around fixed magenta glucose">
  </picture>
</a>

The lobes close and reopen around magenta glucose. Mol* shows an interpolation between
two experimental protein structures with glucose held in a staged pose. The intermediate
shapes illustrate induced fit. The animation cannot establish a binding path or reaction rate.

> "Show hexokinase closing and reopening, with glucose visible through the surface."

[examples/hexokinase_closure/README.md](examples/hexokinase_closure/README.md) |
[Transparent WebP](docs/screenshots/hexokinase_closure_alpha.webp) |
[Static poster](docs/screenshots/hexokinase_closure_alpha_poster.webp).

All previews loop continuously and include static alternatives for browsers that request
reduced motion. The [capture record](docs/active_plans/reports/atp_synthase_gallery.md)
covers the framing and timing of these three examples.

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

From left to right, the views use Rust oxillustrate spheres, Mol\* spheres and a Mol\* smooth
surface. Compare the ligand and magnesium in the
[3N0G example](examples/appearance_3n0g/README.md).

<!-- screenshots:end -->

## Quick start

Render one ten-second clip with [builders/build_trypsin.py](builders/build_trypsin.py).
You need a Git checkout of this project, Bash, Python 3 with pip, curl, shasum, FFmpeg and
a separate checkout of `goodsell-oxillustrate-rs`. Building the renderer requires Rust and Cargo.
See [docs/INSTALL.md](docs/INSTALL.md) for setup or to use an existing executable.

Run from the repository root in Bash. Set `renderer_dir` to the location of the Rust checkout.
The download script fetches missing structures for the gallery and fork, then checks their hashes.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --manifest-path "$renderer_dir/Cargo.toml"
illustrate="$renderer_dir/target/release/illustrate"
source source_me.sh && python3 -m pip install -r pip_requirements.txt
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. Watch the pink ligand stay in the pocket as the
blue protein turns. The coordinates stay fixed throughout the 160 frames. MP4 and GIF
have white backgrounds. For a transparent loop in a browser, open `animation.webp`.
Use `poster.webp` for a transparent still.

## Build the classroom gallery

Each [gallery builder](builders/) chooses one molecule's atoms, colors and motion.
The shared library in [protein_animator/](protein_animator/) handles framing, rendering
and encoding. In the same Bash session, run all twelve in sequence.

```bash
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html` in a browser. Filter by topic, pause the group or enlarge
one molecule. Keep `output/quaternary/` beside `output/showcase/` because the gallery loads
two clips from it. The pair also has a separate comparison at `output/quaternary/index.html`.

See [examples/showcase/README.md](examples/showcase/README.md) for classroom questions
and [examples/quaternary/README.md](examples/quaternary/README.md) for the two-structure
comparison.

**Showing these in class?** Use one MP4 per slide in LibreOffice Impress. All twelve
played that way on our Mac. With twelve movies on one slide, only the first moved.
Use the browser gallery for simultaneous playback. See the
[playback checks](examples/showcase/README.md#verification-on-2026-12-23) and
[media guide](docs/tools/MEDIA.md).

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
