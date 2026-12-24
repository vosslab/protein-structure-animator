# Icosahedral virus capsids

[Watch the capsid tours](../../docs/animations/CAPSIDS.md) in order of increasing
triangulation number, `T`. The [local classroom gallery](README.md#build-the-gallery)
includes all nine tours among its 21 clips. The tours use deposited atomic coordinates.
Each icosahedral model repeats an asymmetric unit 60 times. In the first six tours,
`T` counts coat positions per repeat, giving
60 &times; `T` positions overall. Each color marks one such position across the repeats.
In the three pseudo-`T` tours, the same geometry describes the layout around the shell,
and one protein chain can occupy multiple lattice positions. Colors identify capsomer
groups or vertex proteins. Each shell is scaled to its own panel.
[VIPERdb T-number index](https://viperdb.org/TNumber_Index.php)

<a href="../../docs/animations/capsids/capsid_comparison_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="../../docs/animations/capsids/capsid_comparison_poster.webp">
    <img src="../../docs/animations/capsids/capsid_comparison_demo.webp" width="900"
      alt="Nine capsids with lattice walks. T equals 1, 3, 4, 7, 9 or 13, and pseudo-T equals 21,
      27 or 31. The views pause together at corresponding symmetry axes.">
  </picture>
</a>

The nine labeled views start at a fivefold vertex, pause at a twofold edge midpoint and a
threefold face center, and return to the vertex in 12 seconds.
[Static comparison poster](../../docs/animations/capsids/capsid_comparison_poster.webp)

Only certain `T` values occur because `T = h^2 + hk + k^2`, where `h` and `k` count whole steps
along directions 60 degrees apart on a triangular lattice from one fivefold vertex to the next.
The comparison diagrams lay out those walks. Class I takes straight steps (`k = 0`), Class II
takes equal steps (`h = k`), and Class III takes unequal nonzero steps and gives a skew lattice.
For the Class III walks, look from outside the shell and start along the longer `h` leg.
The turn toward `k` is counterclockwise for laevo HK97 and rice dwarf virus and clockwise
for dextro PM2 and STIV. The HK97 walk `(2, 1)` gives `T = 7`.
For more structures and maps and the proof that `T = 23` is impossible, see
[docs/VIRUS_CAPSIDS.md](../../docs/VIRUS_CAPSIDS.md).
[Triangulation geometry, equation 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8328511/)

[Trace the nine walks on the coats](../../docs/VIRUS_CAPSIDS.md#trace-the-lattice-walks).

## Follow the symmetry axes

<a href="../../docs/figures/capsid_axes.webp">
  <img src="../../docs/figures/capsid_axes.webp" width="900"
    alt="Five green rings surround the vertex, two gold diamonds flank the edge midpoint, and three blue rings alternate with three gold diamonds around the face center.">
</a>

Native cowpea chlorotic mottle virus (1CWP). Each cross marks where the viewing axis meets
the shell. The angles below give the rotation about that axis that repeats the pattern in each
close-up. The moves between views tilt the camera toward a different axis.
[Figure source and method](../../docs/figures/capsid_plates/README.md#three-symmetry-views)

- **Fivefold vertex.** Look for five copies of a feature around the center, spaced 72 degrees
  apart. In the close-up, each green ring marks one copy. Compare the single-color satellite
  tobacco mosaic virus with the gold penton in Douge.
- **Twofold edge midpoint.** Look for a pair of features on opposite sides of the center.
  A 180-degree turn exchanges the two gold diamonds.
- **Threefold face center.** The three blue rings repeat every 120 degrees, as do the three gold
  diamonds. Match color and shape to see why these six subunits around the center have threefold
  symmetry. In rice dwarf virus, look for the small P8 trimers elsewhere on the shell as well.

<a href="../../docs/figures/capsid_trimers.webp">
  <img src="../../docs/figures/capsid_trimers.webp" width="900"
    alt="Same-scale close-ups. Sputnik has one gold trimer centered on the cross. STIV has
    three lavender trimers around the cross. Rings mark chains and triangles group trimers.">
</a>

**Compare threefold centers.** The two close-ups share a scale. Follow the rings through a
120-degree turn about each cross. In Sputnik, the turn cycles the three V20 chains within one
gold trimer. In STIV, it cycles three lavender B345 trimers around a gap. Each triangle groups
three chain centers.
[Figure source and method](../../docs/figures/capsid_plates/README.md#threefold-trimer-close-ups)

Use **Enlarge** in the offline gallery to inspect the individual capsomers in PM2, Sputnik and STIV.

The Appion tour starts from an intended fivefold view, turns 37.377 degrees to a threefold
view, turns a further 20.906 degrees to a twofold view, and retraces those turns.
[Appion symmetry tour](https://github.com/leginon-org/leginon/blob/myami-python3/appion/appionlib/apChimSnapshot.py#L416-L499)

The gallery visits twofold before threefold. The camera uses proper rotations around fixed
shell coordinates to preserve handedness and distributes its roll correction across the three
legs to close the loop.

## Read the modeled shells

The renderer draws overlapping spheres at the deposited protein C-alpha sites. Sphere sizes
are chosen for visual clarity. Each builder uses model 1 and the 60 deposited operations
of assembly 1. The table uses mmCIF label chain IDs and counts the expanded selections.
For the pseudo-`T` coats, the counts give modeled protein chains. Each trimer of a
double-jelly-roll protein contains three chains and supplies six lattice positions.

| Coat model and PDB | Lattice | Count | Selected label chains | C-alpha sites | Builder |
| --- | --- | ---: | --- | ---: | --- |
| Satellite tobacco mosaic virus [1A34](https://www.rcsb.org/structure/1A34) | `T = 1` | 60 positions | A | 8,820 | [build_stmv.py](../../builders/build_stmv.py) |
| Native cowpea chlorotic mottle virus [1CWP](https://www.rcsb.org/structure/1CWP) | `T = 3` | 180 positions | D-F | 28,620 | [build_ccmv.py](../../builders/build_ccmv.py) |
| *Nudaurelia capensis* omega virus [1OHF](https://www.rcsb.org/structure/1OHF) | `T = 4` | 240 positions | A-H, paired AB, CD, EF, GH | 135,780 | [build_nomega.py](../../builders/build_nomega.py) |
| HK97 mature empty Head II [1OHG](https://www.rcsb.org/structure/1OHG) | `T = 7` laevo | 420 positions | A-G | 117,600 | [build_hk97.py](../../builders/build_hk97.py) |
| Mycobacteriophage Douge genome-free gp8 shell [8ZDI](https://www.rcsb.org/structure/8ZDI) | `T = 9` | 540 positions | A-I | 205,020 | [build_douge.py](../../builders/build_douge.py) |
| Rice dwarf virus P8 outer layer [1UF2](https://www.rcsb.org/structure/1UF2) | `T = 13` laevo | 780 positions | C-O | 326,160 | [build_rice_dwarf.py](../../builders/build_rice_dwarf.py) |
| Bacteriophage PM2 [2W0C](https://www.rcsb.org/structure/2W0C) | pseudo-`T = 21` dextro | 660 chains | A-J (P2), K (P1) | 181,500 | [build_pm2.py](../../builders/build_pm2.py) |
| Sputnik virophage [3J26](https://www.rcsb.org/structure/3J26) | pseudo-`T = 27` | 840 chains | A-M (V20), N (V18/19) | 417,960 | [build_sputnik.py](../../builders/build_sputnik.py) |
| Sulfolobus turreted icosahedral virus [3J31](https://www.rcsb.org/structure/3J31) | pseudo-`T = 31` dextro | 1,020 chains | C-Q (B345), A (A223), R (C381) | 345,180 | [build_stiv.py](../../builders/build_stiv.py) |

The shell views omit every atom outside the selected C-alpha sites. Some of the deposited
assemblies include RNA, ions, waters or other proteins.

| PDB | Assembly 1 label chains | Deposited components omitted in full |
| --- | --- | --- |
| 1A34 | A-H | RNA B/C, sulfate D, uridine monophosphate E, water F-H |
| 1CWP | A-F | RNA A-C |
| 1OHF | A-P | Magnesium I-L, water M-P |
| 1OHG | A-I | Sulfate H, chloride I |
| 8ZDI | A-I | None. The deposit contains only gp8. |
| 1UF2 | A-P | P3 core chains A/B, short modeled P7 fragment P |
| 2W0C | A-AA | P3 chains L-O, P6 chain P, calcium ions Q-AA |
| 3J26 | A-N | None. The modeled polymer chains all contribute to the coat. |
| 3J31 | A-R | Internal A55 membrane-anchor fragment B |

- **1A34 and 1CWP.** Compare how the number of coat positions per repeat rises from one
  to three while each shell still has twelve fivefold vertices. 1CWP is the native
  crystal structure from a study that also examined a swollen state.
  [STMV structure](https://www.nature.com/articles/361179a0),
  [CCMV structure](https://doi.org/10.1016/S0969-2126(01)00135-6)
- **1OHF.** Cleavage of each precursor yields a main beta chain and an internal gamma
  peptide that remains in the particle. They appear as separate deposited chains. Each
  beta-gamma pair shares one color and counts as one coat position, giving 480 deposited
  chain copies across 240 positions. [Refined omega virus structure](https://doi.org/10.1016/j.virol.2003.08.045)
- **1OHG.** The symmetric Head II preparation has 12 pentons (chain G) and 60 hexons
  (chains A-F). In the natural phage, a portal replaces one penton, giving 415 major coat
  subunits. The deposit contains the cleaved coat protein. Its N-terminal scaffolding
  fragment has been removed. The C-alpha spheres omit the covalent crosslinks between
  coat subunits. [Head II structure](https://doi.org/10.1016/j.jmb.2003.09.035),
  [HK97 portal and coat counts](https://pmc.ncbi.nlm.nih.gov/articles/PMC1142538/)
- **8ZDI.** The genome-free reconstruction uses icosahedral symmetry to represent 540 gp8
  positions. The complete Douge virion described in the study has 535 gp8 subunits because
  a portal occupies one penton site. [Douge structure](https://doi.org/10.1016/j.celrep.2025.116057),
  [genome-free map](https://www.ebi.ac.uk/emdb/EMD-39978)
- **1UF2.** The 780 outer P8 subunits form 260 trimers on the `T = 13` lattice. The P3 core
  belongs to a separate layer. [Rice dwarf virus structure](https://doi.org/10.1016/j.str.2003.08.012),
  [P8 trimer arrangement](https://journals.asm.org/doi/10.1128/jvi.72.11.8541-8549.1998)
- **2W0C.** PM2 takes the Class III walk `(4, 1)`. Its 600 P2 chains form 200 trimers in four
  color groups (ABC, DEF, G and HIJ). Symmetry completes the mint G trimers at the threefold
  axes. The 60 gold P1 chains form 12 pentameric spikes. Together, the P2 domains and P1
  positions give 1,260 lattice positions. The membrane and genome lack atomic coordinates
  in this deposit. [PM2 virion structure](https://doi.org/10.1016/j.molcel.2008.06.026),
  [PM2 capsid reconstruction](https://doi.org/10.1038/nsmb807)
- **3J26.** Sputnik takes the Class II walk `(3, 3)`. Its 780 V20 chains form 260 trimers in
  five color groups (A, BCD, EFG, HIJ and KLM). The 60 rose chains of the minor capsid protein
  (V18/19, label N) form 12 pentons. These penton chains and the V20 domains make 1,620
  lattice positions. The genome, occasional exterior fibers and additional interior densities
  lack atomic coordinates in this deposit. [Sputnik lattice, Fig. 4](https://doi.org/10.1128/JVI.01957-09),
  [Sputnik coordinate study](https://doi.org/10.1073/pnas.1211702109)
- **3J31.** STIV takes the Class III walk `(5, 1)`. Its 900 B345 chains form 300 trimers in
  five color groups (CDE, FGH, IJK, LMN and OPQ). At each vertex, five mint A223 chains form
  the penton base and five teal C381 chains extend the turret. The B345 domains and inner A223
  domains give 1,860 lattice positions. The C381 turret chains sit above the coat lattice.
  The lipid layer, genome, glycans and variably present petals have no atomic model in this
  deposit. [STIV morphology](https://doi.org/10.1128/JVI.00708-10),
  [STIV coordinate study](https://doi.org/10.1073/pnas.1300601110)

## Check the coordinate coverage

The selected sites have occupancy 1 and no alternate locations. The 1A34 side-chain
alternates are outside the selection. Gaps in the deposits stay as gaps. Chain IDs
below follow mmCIF labels, and residue numbers follow the authors' numbering.

| PDB | Selected chains | Residues without C-alpha coordinates |
| --- | --- | --- |
| 1A34 | A | 1-12 |
| 1CWP | D-F | D 1-41, E/F 1-26 |
| 1OHF | A/C/E/G (beta) | A 1-60, C 1-43, E 1-41 and 141-144, G 1-42 |
| 1OHF | B/D/F/H (gamma) | B 600-644, D 591-644, F 591-592 and 602-605 and 642-644, H 602-613 and 642-644 |
| 1OHG | A-G | 384 (only N modeled) and 385 |
| 8ZDI | A-I | All chains 1, A also 186-197 |
| 1UF2 | C-O | C 48-54, D 49-54, E 50-53, H 48-53, J 49-52, M 51-52, N 48-55. Complete C-alpha coverage in F/G/I/K/L/O. |
| 2W0C | A-K | Complete C-alpha coverage in the deposited sequences |
| 3J26 | A-N | N 1-11 and 374-378. A-M cover the deposited V20 fragment. |
| 3J31 | A, C-R | A 1-2 and 223, C-Q 1, R 1-6 and 205-206 |

The 1OHF sequence reference flags differences at beta residues 37 and 204 and gamma
residue 576. Residue 37 is unmodeled. The 1UF2 reference flags residue 178, modeled as
Ala in all 13 P8 chains. The 8ZDI mutation field is unspecified. The 3J31 deposit includes
a rigid-body fitted A223 segment (residues 135-222). The builders preserve the modeled
coordinates.

## Build the comparison

Follow [INSTALL.md](../../docs/INSTALL.md) for Python, FFmpeg and the native Rust renderer.
Install `rsvg-convert` for the comparison labels. From the checkout root in Bash, set
`illustrate` to the executable path and run these commands. The downloader fills missing
mmCIF files in `output/inputs/` using the PDB IDs in [inputs.txt](inputs.txt) and preserves
existing files. The builders check PDB identity and the structural data needed for each tour.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m examples.showcase.render_capsids --illustrate "$illustrate"
```

Find the nine individual tours in `output/showcase/capsids/`. Each stem combines the lattice
number, name and PDB ID, as in `T07_HK97_1OHG` and `pT31_STIV_3J31`. Each tour has an MP4,
animated WebP, GIF and `_poster.webp`. The folders at `output/showcase/<PDB>/` hold frames,
scenes and `render.json`. Published `_demo.webp` and `_poster.webp` previews share those
stems in [the capsid preview directory](../../docs/animations/capsids/).

The synchronized 1080p three-by-three comparison is at `output/showcase/capsids.mp4` with
`output/showcase/capsids_poster.webp`. Open `output/showcase/capsids.html` offline to see
all nine capsids paused at the fivefold vertex. Choose **All**, **Class I**, **Class II** or
**Class III** to filter the tours by lattice. The symmetry buttons jump to the middle of
the fivefold, twofold and threefold holds at 0.8, 4.9 and 8.2 seconds, respectively.
Choose **Play together** to resume.
Use `python3 -m examples.showcase.render` with the same bootstrap and `--illustrate` option
to build the full gallery, then open `output/showcase/index.html#capsids` for the same comparison.
The production and replay checks are recorded in [CAPSID_VERIFICATION.md](CAPSID_VERIFICATION.md).
