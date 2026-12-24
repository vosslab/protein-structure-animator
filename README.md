# protein-structure-animator

Biology instructors can turn Protein Data Bank structures into looping animations for slides.
Rotating views, molecular cutaways and illustrated mechanisms reveal details a static view
can hide.

[DNA replication](docs/animations/REPLICATION.md) &middot;
[Virus capsids](docs/animations/CAPSIDS.md) &middot;
[Molecular structures](docs/animations/STRUCTURES.md) &middot;
[Molecular machines](docs/animations/MACHINES.md) &middot;
[Quick start](#quick-start)

## Animation highlights

Select a preview to open its loop. Browsers set to reduce motion show stills on this page.

### DNA replication

**[Follow all seven chapters](docs/animations/REPLICATION.md)** from origin opening to chromosome
separation, with teaching stills and a protein close-up reel.

How can helicase keep unwinding DNA as extra turns build up ahead of the fork?

<a href="docs/animations/replication_fork_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_fork_poster.webp">
    <img src="docs/animations/replication_fork_demo.webp" width="896"
      alt="Gold helicase separates the DNA strands while purple gyrase cuts both backbones, passes an intact duplex segment through the opening, and reseals the cuts.">
  </picture>
</a>

Gold helicase opens the strands while purple gyrase relieves the extra twist. The illustrated
mechanism shows two staggered, transient cuts and passage of an intact duplex segment before
resealing. The timing marks teaching beats. See how a single nick relaxes DNA in the
[human Top1 comparison](docs/animations/REPLICATION.md#human-top1-comparison).
To see how helicase gets onto DNA, start with
[helicase loading at the origin](examples/replication_origin/README.md).

### Virus capsids

**[Tour all nine capsids](docs/animations/CAPSIDS.md)** with named stills and a synchronized
comparison from fivefold vertex to edge midpoint to face center.

How does the pattern change as you move from a fivefold vertex to the center of a face?

<table>
  <tr>
    <th scope="col">STMV<br>Class I &middot; <i>T</i> = 1</th>
    <th scope="col">CCMV<br>Class II &middot; <i>T</i> = 3</th>
    <th scope="col">STIV<br>Class III &middot; pseudo-<i>T</i> = 31d</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/capsids/T01_STMV_1A34_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T01_STMV_1A34_poster.webp">
          <img src="docs/animations/capsids/T01_STMV_1A34_demo.webp" width="240"
            alt="Five salmon-colored STMV coat proteins surround a small opening at the vertex">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/T03_CCMV_1CWP_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T03_CCMV_1CWP_poster.webp">
          <img src="docs/animations/capsids/T03_CCMV_1CWP_demo.webp" width="240"
            alt="Five green coat proteins meet at the CCMV vertex, bordered by blue and gold copies">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/pT31_STIV_3J31_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/pT31_STIV_3J31_poster.webp">
          <img src="docs/animations/capsids/pT31_STIV_3J31_demo.webp" width="240"
            alt="Teal STIV turrets rise from mint bases above pink, gold and purple trimers">
        </picture>
      </a>
    </td>
  </tr>
</table>

The camera turns around fixed coats, each at its own scale. Look for five repeats at a vertex,
two at an edge midpoint and three at a face center. STIV's pseudo-<i>T</i> labels the trimer lattice
between its turrets. Trace the straight, equal and skewed walks in the
[virus capsid atlas](docs/VIRUS_CAPSIDS.md#trace-the-lattice-walks).

### Molecular structures

**[Browse all twelve structure views](docs/animations/STRUCTURES.md)** to trace DNA and RNA,
inspect binding pockets, count chains and follow protein folds.

Where does GFP hide the residues that form its fluorescent chromophore?

<table>
  <tr>
    <th scope="col">Nucleosome<br>1AOI</th>
    <th scope="col">Myoglobin<br>1MBN</th>
    <th scope="col">GFP<br>1GFL</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/nucleosome_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/nucleosome_poster.webp">
          <img src="docs/animations/nucleosome_demo.webp" width="171"
            alt="The nucleosome tips to show two arcs of orange and gold DNA in profile">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/myoglobin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/myoglobin_poster.webp">
          <img src="docs/animations/myoglobin_demo.webp" width="158"
            alt="Blue globin fades to reveal a burgundy heme with a gold iron atom at its center">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/gfp_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/gfp_poster.webp">
          <img src="docs/animations/gfp_demo.webp" width="175"
            alt="The green barrel fades to show the central helix with pink residues 65 to 67">
        </picture>
      </a>
    </td>
  </tr>
</table>

Camera motion reveals DNA wrapped around histones. Fading outer atoms uncovers myoglobin's heme
and GFP's central helix. Each structure keeps its deposited coordinates and uses its own scale.

### Molecular machines

**[Compare ATP synthase, GroEL and hexokinase](docs/animations/MACHINES.md)** with preparation
notes, a five-second GroEL preview and a recipe for a twenty-second gold-and-blue GroEL turn.

Which part turns in the ATP synthase cutaway, and which parts shift as hexokinase closes?

<table>
  <tr>
    <th scope="col">ATP synthase<br>Staged rotation</th>
    <th scope="col">Hexokinase<br>Endpoint interpolation</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/atp_synthase_motor.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/atp_synthase_motor_poster.webp">
          <img src="docs/animations/atp_synthase_motor.webp" width="210"
            alt="An amber shaft turns inside a fixed blue stator cutaway across a schematic membrane">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/hexokinase_closure_alpha.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/hexokinase_closure_alpha_poster.webp">
          <img src="docs/animations/hexokinase_closure_alpha.webp" width="210"
            alt="Two translucent blue lobes close and reopen around fixed magenta glucose">
        </picture>
      </a>
    </td>
  </tr>
</table>

The cutaway reveals the ATP synthase shaft. At some staged angles the rotor overlaps the frozen
head. Hexokinase interpolates between two experimental structures around fixed, staged glucose.
The intermediate shapes illustrate closure, and the five-second timing is a presentation choice.

<!-- screenshots:begin (managed by screenshot-docs) -->
<!-- screenshots:end -->

For classroom slides, use one MP4 per LibreOffice Impress slide.

## Quick start

Render a ten-second trypsin clip. Follow [docs/INSTALL.md](docs/INSTALL.md) for the Python
dependencies, curl, FFmpeg and the native Rust renderer. Run from the checkout root in Bash.
If you built the renderer elsewhere, replace the `illustrate` path below with the path to your
executable. The downloader fetches missing classroom and replication structures and preserves
existing inputs.

```bash
bash examples/showcase/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. The camera rocks around blue trypsin while pink
benzamidine stays fixed in its pocket. The same directory holds a transparent WebP loop and poster.

## Build the classroom gallery

See [docs/USAGE.md](docs/USAGE.md#compare-several-molecules) to build the 21 classroom
clips and offline gallery. Open `output/showcase/index.html` to filter the clips by topic
or compare the nine capsid tours at matched symmetry views.

To show all nine capsid tours on a single slide, insert `output/showcase/capsids.mp4`.
See the [playback checks](docs/tools/MEDIA.md#check-each-delivery-separately).

## Choose a workflow

- [docs/USAGE.md](docs/USAGE.md) covers individual renders, the replication series and gallery builds.
- [docs/tools/ANIMATION_BUILDERS.md](docs/tools/ANIMATION_BUILDERS.md) explains how to choose atoms,
  colors and camera paths with the shared animation tools.
- [docs/TOOLS.md](docs/TOOLS.md) helps choose between Goodsell-style atom spheres and Mol*
  surfaces and interactive views.
- [docs/ANIMATION_GUIDANCE.md](docs/ANIMATION_GUIDANCE.md) covers scientific interpretation,
  coordinate fidelity and playback checks.
- [docs/FILE_STRUCTURE.md](docs/FILE_STRUCTURE.md) maps builders, examples and generated files.
- [docs/CODE_ARCHITECTURE.md](docs/CODE_ARCHITECTURE.md) shows how builders use the shared library.

## Licenses and project notes

Project source code uses [LICENSE.LGPL-3.0](LICENSE.LGPL-3.0). Documentation, example materials
and generated previews use [LICENSE.CC-BY-4.0](LICENSE.CC-BY-4.0). The external Rust renderer
is AGPL-3.0-only and Mol* is MIT licensed. ChimeraX has separate commercial and noncommercial
terms. External applications and structural data retain their own licenses.

See [docs/HUMAN_GUIDANCE.md](docs/HUMAN_GUIDANCE.md) for teaching priorities,
[docs/DESIGN_DECISIONS.md](docs/DESIGN_DECISIONS.md) for design choices and
[docs/CHANGELOG.md](docs/CHANGELOG.md) for changes.
