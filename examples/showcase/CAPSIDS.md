# Icosahedral virus capsids

[Watch the capsid gallery](../../README.md#icosahedral-virus-capsids) in order of increasing
triangulation number, `T`. Each icosahedral model repeats an asymmetric unit 60 times. In
these shells, `T` counts coat positions per repeat, giving `60 × T` positions overall.
Each color identifies one position across all 60 repeats. Positions with different colors
can contain the same coat protein in different surroundings. Each shell is scaled to its
own panel. [VIPERdb T-number index](https://viperdb.org/TNumber_Index.php)

## Follow the symmetry axes

- **Fivefold vertex.** Look for five copies of a feature around the center, spaced 72 degrees
  apart. Compare the single-color satellite tobacco mosaic virus with the gold penton in Douge.
- **Twofold edge midpoint.** Look for a pair of features on opposite sides of the center.
  A half turn about the line of sight exchanges them.
- **Threefold face center.** Look for three copies of a feature spaced 120 degrees apart.
  In rice dwarf virus, look for the small P8 trimers elsewhere on the shell as well.

The Appion tour starts from an intended fivefold view, turns 37.377 degrees to a threefold
view, turns a further 20.906 degrees to a twofold view, and retraces those turns. This tour
visits an adjacent twofold edge midpoint and threefold face center before returning to the
starting vertex. It uses proper rotations to preserve handedness and distributes the roll
correction across the three legs to close the loop. The camera moves around fixed shell
coordinates. [Appion symmetry tour](https://github.com/leginon-org/leginon/blob/myami-python3/appion/appionlib/apChimSnapshot.py#L416-L499)

## Read the modeled shells

The renderer draws overlapping spheres at the deposited protein C-alpha sites. Sphere sizes
are chosen for visual clarity. Each builder uses model 1 and the 60 deposited operations
of assembly 1. The table uses mmCIF label chain IDs and counts the expanded selections.

| Coat model and PDB | `T` | Positions | Selected label chains | C-alpha sites | Builder |
| --- | ---: | ---: | --- | ---: | --- |
| Satellite tobacco mosaic virus [1A34](https://www.rcsb.org/structure/1A34) | 1 | 60 | A | 8,820 | [build_stmv.py](../../builders/build_stmv.py) |
| Native cowpea chlorotic mottle virus [1CWP](https://www.rcsb.org/structure/1CWP) | 3 | 180 | D-F | 28,620 | [build_ccmv.py](../../builders/build_ccmv.py) |
| *Nudaurelia capensis* omega virus [1OHF](https://www.rcsb.org/structure/1OHF) | 4 | 240 | A-H, paired AB, CD, EF, GH | 135,780 | [build_nomega.py](../../builders/build_nomega.py) |
| HK97 mature empty Head II [1OHG](https://www.rcsb.org/structure/1OHG) | 7 laevo | 420 | A-G | 117,600 | [build_hk97.py](../../builders/build_hk97.py) |
| Mycobacteriophage Douge genome-free gp8 shell [8ZDI](https://www.rcsb.org/structure/8ZDI) | 9 | 540 | A-I | 205,020 | [build_douge.py](../../builders/build_douge.py) |
| Rice dwarf virus P8 outer layer [1UF2](https://www.rcsb.org/structure/1UF2) | 13 laevo | 780 | C-O | 326,160 | [build_rice_dwarf.py](../../builders/build_rice_dwarf.py) |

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

The 1OHF sequence reference flags differences at beta residues 37 and 204 and gamma
residue 576. Residue 37 is unmodeled. The 1UF2 reference flags residue 178, modeled as
Ala in all 13 P8 chains. The 8ZDI mutation field is unspecified. The builders preserve
the deposited coordinates.

## Build the comparison

Follow [INSTALL.md](../../docs/INSTALL.md) for Python, FFmpeg and the native Rust renderer.
Install `rsvg-convert` for the comparison labels. From the checkout root in Bash, set
`illustrate` to the executable path and run these commands. The downloader verifies the
original mmCIF files against [inputs.sha256](inputs.sha256).

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m examples.showcase.render_capsids --illustrate "$illustrate"
```

The command writes six individual tours under `output/showcase/<PDB>/` and a synchronized
comparison at `output/showcase/capsids.mp4` with `output/showcase/capsids_poster.webp`.
Use `python3 -m examples.showcase.render` with the same bootstrap and `--illustrate` option
to build the full gallery and publish `output/showcase/index.html#capsids` locally.
