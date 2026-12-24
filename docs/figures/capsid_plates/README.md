# Capsid figure methods

## Regenerate the plates

Follow [INSTALL.md](../../INSTALL.md#native-rust-renderer) for the native Rust renderer,
`rsvg-convert` and Atkinson Hyperlegible Next. Place the original mmCIF files
`1CWP.cif`, `1OHG.cif`, `1SVA.cif`, `3J26.cif` and `3J31.cif` in `output/inputs/`.
The capture script checks that each file identifies the requested PDB entry and contains usable
structural data. The gallery downloader, `bash examples/showcase/download_inputs.sh`, fetches
missing entries from [inputs.txt](../../../examples/showcase/inputs.txt) and preserves existing files.
[1CWP mmCIF](https://files.rcsb.org/download/1CWP.cif),
[1OHG mmCIF](https://files.rcsb.org/download/1OHG.cif),
[1SVA mmCIF](https://files.rcsb.org/download/1SVA.cif),
[3J26 mmCIF](https://files.rcsb.org/download/3J26.cif),
[3J31 mmCIF](https://files.rcsb.org/download/3J31.cif)

Set `illustrate` to the executable path and run from the checkout root.

```bash
source source_me.sh && python3 devel/capture_capsid_plates.py --illustrate "$illustrate"
```

The command refreshes [capsid_axes.webp](../capsid_axes.webp),
[capsid_handedness.webp](../capsid_handedness.webp) and
[capsid_trimers.webp](../capsid_trimers.webp) in `docs/figures/`
at WebP quality 90. The seven JSON scenes use model 1 and operations 1-60 of biological
assembly 1. They draw spheres with a radius of 3.7 &Aring; at the deposited protein
C-alpha sites. The script restores each native PNG to its 640 &times; 640 canvas
using the reported crop origin, then composites the editable SVG annotations.

## Three symmetry views

The cowpea chlorotic mottle virus (CCMV) plate uses the native 1CWP coat, with 28,620
C-alpha sites in label chains D-F across the assembly. RNA chains A-C are outside
the selection. [PDB 1CWP](https://www.rcsb.org/structure/1CWP),
[Speir et al.](https://pubmed.ncbi.nlm.nih.gov/7743132/)

The scene files preserve the gallery tour's dwell cameras. The cross projects the
assembly center to pixel (320, 320), where the viewing axis meets the shell. For each
marked chain, average its C-alpha coordinates, apply the indicated assembly operations,
and project the centroids with the scene camera. The marked copies are the closest to
the axis on the visible half of the shell.

The table gives the marker assignments and the panel origins on the finished plate.

| Scene | Tour frame | Label chain and operation IDs | Marker | Panel origin |
| --- | ---: | --- | --- | --- |
| [1cwp_fivefold.json](1cwp_fivefold.json) | 000 | D (1-5) | Green copies, rings | (24, 174) |
| [1cwp_twofold.json](1cwp_twofold.json) | 082 | F (1, 6) | Gold copies, diamonds | (464, 174) |
| [1cwp_threefold.json](1cwp_threefold.json) | 148 | E (1, 10, 23), F (2, 6, 24) | Blue copies, rings. Gold copies, diamonds. | (904, 174) |

Crop each native canvas to `(192, 216, 448, 424)` and enlarge it to 416 &times; 338
pixels. Register a projected point by subtracting the crop origin (192, 216),
multiplying by 1.625 and adding the panel origin. The
[capsid_axes.svg](capsid_axes.svg) overlay labels the ideal 72-, 180- and 120-degree
rotations.

## Two lattice hands

HK97 Head II (1OHG) uses gp5 label chains A-G. G forms the axial pentamers,
and A-F form the off-axis hexamers. The plate includes 117,600 C-alpha sites.
Sulfate H and chloride I are outside the selection.
[PDB 1OHG](https://www.rcsb.org/structure/1OHG),
[Helgstrand et al.](https://pubmed.ncbi.nlm.nih.gov/14643655/)

SV40 (1SVA) uses all six deposited VP1 label chains A-F. F forms the axial
pentamers, and A-E form the off-axis pentamers. The plate includes 123,420 C-alpha
sites. Missing C-alpha positions in mmCIF label numbering are A/B 1-13, C 1-13 and
356-361, D 1-12 and 344-361, E 1-14, and F 1-14 and 356-361. The deposit models VP1.
[PDB 1SVA](https://www.rcsb.org/structure/1SVA),
[Stehle et al.](https://pubmed.ncbi.nlm.nih.gov/8805523/)

Average the C-alpha centroids of the five axial chain copies at each vertex, and
average the off-axis chain centroids from each operation. The convex hull of the
72 radial unit directions gives 12 sites with five neighbors and 60 sites with six
neighbors. The marked walk follows three hull edges. The first two steps follow a
lattice row and the third turns toward the adjacent fivefold vertex. Viewed from
outside the shell, HK97 turns left (*laevo*) and SV40 turns right (*dextro*).
[Published comparison of the two hands](https://pmc.ncbi.nlm.nih.gov/articles/PMC1783380/)

The table lists the four capsomer centers from left to right and the panel origins on
the finished plate. Parentheses give the operation IDs to apply to each label chain.

| Scene | Start vertex | First site | Second site | End vertex | Panel origin |
| --- | --- | --- | --- | --- | --- |
| [1ohg.json](1ohg.json) | G (26-30) | A-F (26) | A-F (53) | G (51-55) | (40, 176) |
| [1sva.json](1sva.json) | F (36-40) | A-E (36) | A-E (35) | F (31-35) | (760, 176) |

Project the centers with the scene camera and add the panel origin to the native
coordinates. Both cameras use proper rotations (determinant +1), look along an
exterior twofold axis and place the two marked vertices on a horizontal line. Each
scene scales its shell independently to a similar display size.
[capsid_handedness.svg](capsid_handedness.svg) connects the projected centers.

## Threefold trimer close-ups

The Sputnik and STIV scenes use the coat selections in
[CAPSIDS.md](../../../examples/showcase/CAPSIDS.md#read-the-modeled-shells). Both cameras reuse the
orientation of the gallery's threefold hold (frame 148). The viewing axes project to (320, 320).
Set both scales to 3.5 pixels per &Aring; and place the restored native canvases at (40, 176) for
Sputnik and (760, 176) for STIV. The shared 50 &Aring; scale bar spans 175 pixels on the plate.

On the camera-facing half of each shell, take the three A chain centers (Sputnik) or the three
O/P/Q trimer centers (STIV) closest to the axis. Average the three chain centers for each trimer.

| Scene | Marked trimer groups (mmCIF label chain and assembly operation) |
| --- | --- |
| [3j26_threefold.json](3j26_threefold.json) | One V20 trimer, chain A at operations 1, 10 and 23 |
| [3j31_threefold.json](3j31_threefold.json) | Three B345 trimers, chains O, P and Q at each of operations 1, 10 and 23 |

Operation 10 cycles the copies from 1 to 10 to 23 and back to 1. For Sputnik this cycles
the three chains inside the axial trimer. For STIV it cycles three entire trimers around
the axis. Apply the assembly operation to each chain's C-alpha centroid, project it with the
scene camera and add the panel origin. In [capsid_trimers.svg](capsid_trimers.svg), each ring
marks a projected centroid, each triangle joins three centers in a trimer, and the crosses
mark the axes.

## Nine lattice walks

Build the nine capsid tours using the commands in
[CAPSIDS.md](../../../examples/showcase/CAPSIDS.md#build-the-comparison).
Keep their original mmCIF files and the generated frames, scenes and render records
in place. From the checkout root, run this command to refresh
[capsid_walks.webp](../capsid_walks.webp).

```bash
source source_me.sh && python3 devel/capture_capsid_walks.py
```

For each coat, the script reads the first frame of the twofold hold from
`output/showcase/<PDB>/render.json` and uses its matching scene and PNG. It places
the PNG on the 640 &times; 640 canvas at the recorded whole-motion crop origin.
It rotates the view and projected points together by 90 degrees counterclockwise
so the path reads from left to right. It scales the result to a 306-pixel tile and
composites the SVG labels and paths. The finished figure uses WebP quality 90.

[walks.json](walks.json) lists the stops in path order, with each stop defined by one
or more groups of mmCIF label chains and assembly operation IDs. For each group, apply
the operations to the chain C-alpha centroids and average the resulting chain centers
with equal weight. Average the group centers and project that point through the held
scene camera. Each rice dwarf virus stop averages five or six P8 trimer centers.
The omega virus stops use the beta chains, and the STIV endpoints use A223 penton
bases. The three pseudo-T coats use trimer centers for their intermediate stops.
