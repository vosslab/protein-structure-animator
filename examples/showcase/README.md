# Molecules in motion

Watch the [twelve molecular structure loops](../../docs/animations/STRUCTURES.md) and
[nine capsid tours](../../docs/animations/CAPSIDS.md). Ask students what a single view
hides. Build the [local browser gallery](#build-the-gallery) to filter by topic, pause
the group or enlarge a molecule and scrub through its motion. The structures have
independent scales. Cameras, colors and opacity change while coordinates stay fixed.

[![Twelve labeled structure posters grouped by assembly, binding sites, DNA and RNA, and single chains](../../docs/figures/showcase_overview.webp)](../../docs/figures/showcase_overview.webp)

[Enlarge the posters](../../docs/figures/showcase_overview.webp) or jump to the
[teaching questions and builders](#teaching-questions-and-selections).

## Look inside a pocket

<a href="../../docs/animations/trypsin_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="../../docs/animations/trypsin_poster.webp">
    <img src="../../docs/animations/trypsin_demo.webp" width="192"
      alt="Blue trypsin turns to reveal more and then less of pink benzamidine in the pocket">
  </picture>
</a>

The camera rocks around trypsin. Pink benzamidine stays bound even when the protein hides
part of it. This ten-second preview uses every other source frame.
[Static poster](../../docs/animations/trypsin_poster.webp)
To make this clip, follow the [quick start](../../README.md#quick-start).
For a tour of the gallery controls, see [USAGE.md](../../docs/USAGE.md).

## Build the gallery

Follow [INSTALL.md](../../docs/INSTALL.md) for Python, FFmpeg, the native Rust
renderer and `rsvg-convert` for the capsid labels. From the checkout root in Bash, set
`illustrate` to the renderer's executable path.
The downloader fetches missing entries from [inputs.txt](inputs.txt), preserves
existing mmCIF files and validates their entry IDs and coordinates. Render records
identify the files used in a particular build by their hashes.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html` in a browser. The gallery reads ten clips from
`output/showcase/<ID>/`, nine capsid tours from `output/showcase/capsids/`, and two
clips from `output/quaternary/<ID>/`. Keep `output/showcase/` and `output/quaternary/`
side by side. The [quaternary comparison](../quaternary/README.md) has its own
page at `output/quaternary/index.html`.

Each builder writes a transparent WebP loop and poster at quality 95, an MP4 and GIF
on white, PNG frames, native scenes, crop metadata and a render record.
Capsid WebP and GIF loops fit within 420 pixels per side to reduce file size while retaining
the tour's 20 fps. Their MP4s and posters use the full frame dimensions. For example, the HK97
files in `output/showcase/capsids/` are `T07_HK97_1OHG.mp4`, `T07_HK97_1OHG.webp`,
`T07_HK97_1OHG.gif` and `T07_HK97_1OHG_poster.webp`. The per-structure directories
retain the scenes, frames and render records.
[render.py](render.py) calls the individual builders, makes the synchronized capsid comparison,
generates the full and capsid-only galleries, and copies the quaternary page.

## Compare capsid symmetry

Open `output/showcase/capsids.html` after either build, or use `output/showcase/index.html#capsids`
in the full gallery. All nine capsids start paused at the fivefold vertex.
Filter by lattice class to compare the `h` and `k` step patterns. Use the symmetry buttons to
jump to the vertex, edge midpoint or face center, then choose **Play together** to resume.
Choose **Watch the synchronized comparison** for one 3 x 3 movie.

See [CAPSIDS.md](CAPSIDS.md) for teaching prompts, coat selections and the capsid-only build.
Find lattice geometry and coat terminology in [docs/VIRUS_CAPSIDS.md](../../docs/VIRUS_CAPSIDS.md).

## Teaching questions and selections

BIOL 301 uses lysozyme in Lecture 2, trypsin and subunit models in Lecture 4, DNA
packaging in Lecture 18, GFP and tRNA in Lecture 21, and ubiquitin in Lecture 25.
Biochemistry Lectures 3e and 7c connect the hemoglobin tetramer to a comparison with
myoglobin. Try the questions below with the gallery paused, then play to check predictions.

Biochemistry Lecture 2e also asks which amino acid can form a disulfide bond.
Try the crambin view before naming cysteine.

| Builder | PDB | Ask the class |
| --- | --- | --- |
| [build_hemoglobin.py](../../builders/build_hemoglobin.py) | [2HHB](https://www.rcsb.org/structure/2HHB) | As the four chains turn, where do the burgundy hemes come into view? |
| [build_collagen.py](../../builders/build_collagen.py) | [1BKV](https://www.rcsb.org/structure/1BKV) | Where do the pink hydroxyprolines cluster along the triple helix? |
| [build_isomerase.py](../../builders/build_isomerase.py) | [1TIM](https://www.rcsb.org/structure/1TIM) | As the two copies fade in turn, which parts interlock? |
| [build_lysozyme.py](../../builders/build_lysozyme.py) | [1LYZ](https://www.rcsb.org/structure/1LYZ) | What shape surrounds pink Glu35 and gold Asp52? |
| [build_trypsin.py](../../builders/build_trypsin.py) | [3PTB](https://www.rcsb.org/structure/3PTB) | Which angle reveals the most pink benzamidine? Can you spot the gold calcium? |
| [build_myoglobin.py](../../builders/build_myoglobin.py) | [1MBN](https://www.rcsb.org/structure/1MBN) | Where is the gold iron atom when you see the burgundy heme face-on? |
| [build_dna.py](../../builders/build_dna.py) | [1BNA](https://www.rcsb.org/structure/1BNA) | As the band moves along 12 base pairs, where do you see a wider groove? |
| [build_nucleosome.py](../../builders/build_nucleosome.py) | [1AOI](https://www.rcsb.org/structure/1AOI) | When the disc tips on edge, how many DNA wraps can you distinguish? |
| [build_trna.py](../../builders/build_trna.py) | [1EHZ](https://www.rcsb.org/structure/1EHZ) | Where is the pink anticodon (34-36) relative to the gold CCA end (74-76)? |
| [build_ubiquitin.py](../../builders/build_ubiquitin.py) | [1UBQ](https://www.rcsb.org/structure/1UBQ) | Where does the teal sequence trace meet the gold tail (71-76)? |
| [build_gfp.py](../../builders/build_gfp.py) | [1GFL](https://www.rcsb.org/structure/1GFL) | Where do the pink residues 65-67 sit relative to the green barrel? |
| [build_crambin.py](../../builders/build_crambin.py) | [1CRN](https://www.rcsb.org/structure/1CRN) | When do two sulfur atoms of one color appear to overlap? |

## How to read the highlights

- **Sequence.** The B-DNA highlight follows paired residues `n` and `25 - n` on the
  antiparallel strands. On ubiquitin, teal advances from residue 1 toward 70 and retreats.
  The gold tail stays in place. These color changes are reading aids.
- **Depth.** Myoglobin, GFP, crambin and isomerase use a second render of the highlighted
  atoms from the same viewpoint. Blending the two images reveals heme, GFP's central
  segment, the disulfides or one subunit. In myoglobin the camera moves from the exposed
  heme edge to a view along the normal to its four nitrogen atoms.
- **Pairs.** Crambin's deposit lists three disulfides. Gold marks Cys3-Cys40, pink marks
  Cys4-Cys32 and teal marks Cys16-Cys26. Smaller sulfur spheres help separate the two
  partners in each pair. The background protein stays translucent.

## Coordinate review

See [CAPSIDS.md](CAPSIDS.md) for capsid selections and the
[pair notes](../quaternary/README.md) for 2HHB and 1BKV. The other ten original clips use
assembly 1 with identity operations. These deposits have no alternate atom locations.
The filtered builders omit waters and zero-occupancy rows.
[structures.py](../../protein_animator/structures.py) compares every field of the selected atom
table after writing and reloading `selected.cif`. Review any alternate conformer in the selection
before building a clip from a revised deposit.

- 1GFL uses the Q80R construct, chain A alone. Chain B forms a separate assembly. Residues
  231-238 are unobserved in A. The central segment spans 57-74, with Ser65, Tyr66 and
  Gly67 shown in pink as represented in the deposit. No emission or chemistry is modeled.
- 3PTB omits 86 zero-occupancy atoms. 1LYZ has no bound substrate. 1MBN retains the
  deposited OH group in teal in the full view. The second layer shows heme alone.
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
- Checked the selected atom tables against the deposits. The three sulfur pairs matched
  the recorded disulfides at 2.004, 2.035 and 2.051 angstroms. Each highlighted DNA pair
  combined complementary bases on opposite strands.
- Compared adaptive and reference outlines on trypsin, crambin, hemoglobin and the nucleosome.
  Rebuilt all twelve with the vector default in the SVG-capable `illustrate` 26.12.0.
  The first trypsin swing hid benzamidine.
  A 26-degree offset and a 22-degree swing kept pink visible. Shifting the lysozyme camera
  kept both Glu35 and Asp52 visible. Calcium can still disappear behind trypsin.
- Rendered all 2,050 frames with a single Rust executable. Five fresh renders per builder,
  including the first and last views, matched the corresponding saved frames. The builders
  check input and executable hashes around rendering.
- Decoded every MP4, GIF and WebP and inspected intermediate frames and loop seams.
  Hemoglobin uses 150 frames at 10 fps and collagen uses 300 at 20 fps, both for 15 seconds.
  The other ten use 160 frames at 16 fps for 10 seconds (9.999 seconds in WebP). GIFs and
  WebPs loop continuously. The quality-95 WebPs retained the source alpha across all
  2,050 frames. The largest of the 48 files was the 15.43 MiB hemoglobin GIF.
- Chrome played all twelve local MP4s. Checked pause, four filters, enlargement, resume
  and reduced-motion start. A second hemoglobin build replaced an earlier 300-frame
  sequence with 150 frames and left unrelated files in place.
- On a local rendering of the README, Chrome 159 and Firefox 162 played all sixteen
  loops past the first cycle and selected stills for reduced motion. The four tables
  fit desktop and phone widths. All twelve classroom previews retained transparent
  margins. The largest quality-90 preview in this set was hemoglobin at 1.87 MiB.
- LibreOffice Impress 26.8.4.1 on macOS played all twelve embedded MP4s in a windowed
  slideshow with one movie per slide. The slides advanced every four seconds.
  Captures showed changing views on each slide. With all twelve movies on a single
  slide, only the first (DNA) moved during a 17-second check. Use the browser for
  side-by-side animation. These samples establish visible motion. They do not measure
  exact playback speed or confirm a full loop in Impress.
