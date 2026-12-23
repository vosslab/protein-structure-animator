# Molecules in motion

Use the gallery to ask students what stays hidden in a single view. Filter by topic, pause the
group or enlarge a molecule and scrub through its turn. The structures have independent scales.
All twelve clips change viewpoint only. They show no folding, binding event or measured kinetics.

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Twelve labeled structure posters grouped by assembly, binding sites, DNA and RNA, and single chains](../../docs/screenshots/showcase_overview.webp)](../../docs/screenshots/showcase_overview.webp)

[Enlarge the posters](../../docs/screenshots/showcase_overview.webp) or jump to the
[teaching questions and builders](#teaching-questions-and-selections).

## Look inside a pocket

<a href="../../docs/screenshots/trypsin_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="../../docs/screenshots/trypsin_poster.webp">
    <img src="../../docs/screenshots/trypsin_demo.webp" width="271"
      alt="Blue trypsin turns to reveal more and then less of pink benzamidine in the pocket">
  </picture>
</a>

The camera rocks around trypsin. Pink benzamidine stays bound even when the protein hides
part of it. This ten-second preview uses every other source frame at half size.
[Static poster](../../docs/screenshots/trypsin_poster.webp)
<!-- screenshots:end -->

To make this clip, follow the [quick start](../../README.md#quick-start).
For a tour of the gallery controls, see [USAGE.md](../../docs/USAGE.md).

## Build the gallery

Follow [INSTALL.md](../../docs/INSTALL.md) for Python, FFmpeg and the native Rust
renderer. From the checkout root in Bash, set `illustrate` to the executable's path.
The downloader checks [inputs.sha256](inputs.sha256) and fetches missing files.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html` in a browser. The gallery reads ten clips from
`output/showcase/<ID>/` and two from `output/quaternary/<ID>/`. Keep these directories
side by side. The [quaternary comparison](../quaternary/README.md) has its own page at
`output/quaternary/index.html`.

Each builder writes a transparent WebP and poster, an MP4 and GIF on white, PNG frames,
native scenes, crop metadata and a render record. [render.py](render.py) calls the same
builders as the individual commands and copies both gallery pages after rendering.

## Teaching questions and selections

BIOL 301 uses lysozyme in Lecture 2, trypsin and subunit models in Lecture 4, DNA
packaging in Lecture 18, GFP and tRNA in Lecture 21, and ubiquitin in Lecture 25.
Biochemistry Lectures 3e and 7c connect the hemoglobin tetramer to a comparison with
myoglobin. Try the questions below with the gallery paused, then play to check predictions.

The camera rocks around a site for trypsin, lysozyme and myoglobin. The other nine views
make a full turn.

| Builder | PDB | Ask the class |
| --- | --- | --- |
| [build_hemoglobin.py](../../builders/build_hemoglobin.py) | [2HHB](https://www.rcsb.org/structure/2HHB) | As the four chains turn, where do the burgundy hemes come into view? |
| [build_collagen.py](../../builders/build_collagen.py) | [1BKV](https://www.rcsb.org/structure/1BKV) | Where will one chain reappear after it passes behind the other two? |
| [build_isomerase.py](../../builders/build_isomerase.py) | [1TIM](https://www.rcsb.org/structure/1TIM) | Where do the teal and violet copies of the same protein meet? |
| [build_lysozyme.py](../../builders/build_lysozyme.py) | [1LYZ](https://www.rcsb.org/structure/1LYZ) | What shape surrounds the two pink residues, Glu35 and Asp52? |
| [build_trypsin.py](../../builders/build_trypsin.py) | [3PTB](https://www.rcsb.org/structure/3PTB) | Which angle reveals the most pink benzamidine? Can you spot the gold calcium? |
| [build_myoglobin.py](../../builders/build_myoglobin.py) | [1MBN](https://www.rcsb.org/structure/1MBN) | How much of the burgundy heme can you see compared with hemoglobin? |
| [build_dna.py](../../builders/build_dna.py) | [1BNA](https://www.rcsb.org/structure/1BNA) | Where do the two strands of this 12-base-pair duplex form a wider groove? |
| [build_nucleosome.py](../../builders/build_nucleosome.py) | [1AOI](https://www.rcsb.org/structure/1AOI) | Where do the orange and gold DNA strands enter and leave the histone core? |
| [build_trna.py](../../builders/build_trna.py) | [1EHZ](https://www.rcsb.org/structure/1EHZ) | Where is the pink anticodon (34-36) relative to the gold CCA end (74-76)? |
| [build_ubiquitin.py](../../builders/build_ubiquitin.py) | [1UBQ](https://www.rcsb.org/structure/1UBQ) | Where does the gold tail (71-76) extend beyond the rest of the protein? |
| [build_gfp.py](../../builders/build_gfp.py) | [1GFL](https://www.rcsb.org/structure/1GFL) | As the green barrel turns, does its height or width change more? |
| [build_crambin.py](../../builders/build_crambin.py) | [1CRN](https://www.rcsb.org/structure/1CRN) | Which gold sulfur atoms disappear as the structure turns? |

## Coordinate review

See the [pair notes](../quaternary/README.md) for 2HHB and 1BKV. The other ten use
assembly 1 with identity operations. No alternate atom locations occur. The builders keep
positive-occupancy rows and omit waters. [structures.py](../../protein_animator/structures.py)
compares every field of the selected atom table after writing and reloading `selected.cif`.

- 1GFL uses the Q80R construct, chain A alone. Chain B forms a separate assembly. Residues
  231-238 are unobserved in A. The view shows no emission or chromophore chemistry.
- 3PTB omits 86 zero-occupancy atoms. 1LYZ has no bound substrate. 1MBN retains the
  deposited OH group in gold.
- 1AOI shows DNA chains I and J around eight histones. It lacks 31 residues across A, B,
  C and G. The builder omits six Mn ions. 1EHZ retains modified nucleotides and omits
  six Mg and three Mn ions.
- 1UBQ retains partial occupancies in the tail (73-76). Sphere size does not encode occupancy.
  Of the ten structures rendered from selected files, only 1GFL flags a mutation.
  No missing atoms are rebuilt.

## Verification on 2026-12-23

- The native renderer read original or reimported atom tables. Selected atom counts were
  4,556 (2HHB), 563 (1BKV), 3,740 (1TIM), 1,001 (1LYZ), 1,553 (3PTB), 1,260 (1MBN),
  486 (1BNA), 12,366 (1AOI), 1,652 (1EHZ), 602 (1UBQ), 1,825 (1GFL) and 327 (1CRN).
- Reviewed intermediate views and seam differences. The first trypsin swing hid benzamidine.
  Offsetting the camera by 26 degrees and reducing the swing to 22 degrees each way kept
  pink visible throughout. Calcium and crambin sulfur can disappear behind other atoms.
- Decoded all MP4s. The pair has 300 frames at 20 fps, the others 160 at 16 fps.
  GIF and WebP have continuous-loop flags and the same frame counts. Measured durations were
  15 seconds for the pair and 10 seconds for the others (9.999 seconds for their WebPs).
  The decoded WebPs retained transparent corners.
- Compared five fresh native renders per builder with the corresponding source frames,
  including first and last. All 60 matched. A separate run of the collection command
  rendered and encoded all 2,200 frames. The external executable changed while crambin
  was encoding. Rebuilding that clip with a stable copy reproduced its frames and media.
  Each build now checks the input and executable hashes before and after rendering.
- Chrome played all twelve MP4s from a copy containing just the gallery pages and media.
  Checked pause, all four filters, enlargement, resume and the reduced-motion start.
  All 48 local media paths resolved. Impress playback of this collection remains untested.
