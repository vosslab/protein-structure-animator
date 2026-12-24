# Replication structure record

These notes identify the deposited protein geometry used for chapters 3-7. The renderer retains
positive-occupancy polymer C-alpha sites from the named author chains and omits every other atom.
Drawn DNA, RNA, labels, docking, departures, and timing are teaching staging. An endpoint
interpolation is not a measured pathway or rate; an authored tilt or hinge is not an observed motion.

Chapters 1 and 2 have their own records in
[replication_origin/README.md](../replication_origin/README.md#where-the-shapes-come-from)
and [replication_fork/README.md](../replication_fork/README.md#where-the-shapes-come-from).

## Selection summary

| Chapter | Role and deposited selection | Experiment | Positive C-alpha sites |
| --- | --- | --- | ---: |
| 3 | SSB: [4MZ9] A-D to [1EYG] A-D | 2.20 A to 2.80 A X-ray; *E. coli* | 456 to 440 |
| 3 | DnaG primase: [3B39] A | 2.35 A X-ray; *E. coli* K-12 | 317 |
| 4 | Clamp loader: [8VAL] A-G to [8VAQ] A-G | 3.70 A to 3.80 A cryo-EM; *E. coli* | 2,523 to 2,529 |
| 4 | Leading Pol III handoff: [5FKW] A-D; clamp B-C | 7.30 A cryo-EM; *E. coli* | 1,878; 732 |
| 5 | Lagging Pol III: [5FKU] A-E to [5FKV] A-E | 8.34 A to 8.04 A cryo-EM; *E. coli* | 2,219 to 2,213 |
| 6 | Pol I Klenow region: [8OO6] A to [8OOY] A | 4.30 A to 4.00 A cryo-EM; *E. coli* | 604 to 604 |
| 6 | LigA: [2OWO] A | 2.30 A X-ray; *E. coli* K-12 | 586 |
| 7 | Topo IV proxy: [4I3H] A-B | 3.70 A X-ray; *S. pneumoniae* | 2,073 |

For every endpoint pair, the identity is `auth_asym_id`, `label_seq_id`, and `label_comp_id`,
ordered as they occur in the reference file. The ordered intersection also requires positive
occupancy and a finite first-model coordinate. For a named C-alpha alternate conformer, the
renderer selects the highest occupancy and uses the lexical alternate ID to break a tie. A genuine
duplicate identity, rather than distinct named alternates, fails selection. Zero-occupancy rows,
all non-C-alpha atoms, nucleic acids, waters, and small molecules do not enter the rendered
protein. Missing residue and atom rows remain deposition evidence, not invented geometry.

## Chapter 3 priming

[4MZ9](https://www.rcsb.org/structure/4MZ9) assembly 1 provides SSB author chains A-D as
the 456-site start endpoint. [1EYG](https://www.rcsb.org/structure/1EYG) provides its
440-site chymotryptic, ssDNA-bound A-D endpoint. The 439 common sites use the identity rule
above. For these matches, each 1EYG author residue number is the corresponding 4MZ9 author
residue number plus 1000, 2000, 3000, or 4000 for chain A, B, C, or D. Chain A registration
anchors map 4MZ9 residues 5-20, 29-37, 54-80, and 90-106 to 1EYG residues 1005-1020,
1029-1037, 1054-1080, and 1090-1106. The corresponding ranges in chains B-D use offsets 2000,
3000, and 4000. They provide 276 sites and RMSD 0.600038 A. 4MZ9 chain A residues 17 and 111
each have A/B C-alpha alternates
at 0.50 occupancy; the lexical tiebreak selects A for both sites. The endpoint display is 4MZ9
to 1EYG and back; intermediate coordinates are illustrative.
The deposited 4MZ9 assembly is a tetramer, as is the selected 1EYG asymmetric-unit tetramer
(not either listed dimer assembly). Both entries report no mutation. 1EYG is a 116-residue
chymotryptic fragment, so its flexible tails are absent. Omitted DNA is present only in 1EYG.
The renderer omits that DNA, water, and every other non-selected atom. The primary reports are
[Shishmarev et al.](https://doi.org/10.1093/nar/gkt1238) for 4MZ9 and
[Raghunathan et al.](https://doi.org/10.1038/77943) for 1EYG.
Full endpoint omissions are in the priming
`output/replication_priming/render.json` artifact.

[3B39](https://www.rcsb.org/structure/3B39) assembly 1 supplies DnaG catalytic domain A
(317 sites); B and its separate DNA are not selected. This catalytic-domain construct has an
engineered Arg320Cys substitution and a partly modeled Ser-Asn-Ala N-terminal expression tag
at author residues 108-110. A has five unobserved-or-zero-occupancy residue rows and no
unobserved atom rows. DNA C and water are omitted. DnaG makes a rigid authored tilt, not a
claimed primase trajectory. [Corn et al.](https://doi.org/10.1038/nsmb.1373) report the structure.

## Chapters 4 and 5 clamp and Pol III

[8VAL](https://www.rcsb.org/structure/8VAL) is the open-DNA primer-template clamp-loader
state and [8VAQ](https://www.rcsb.org/structure/8VAQ) the closed-DNA1 state. The selected
asymmetric-unit A-G complex is delta, three DnaX/tau subunits, delta-prime, and the complete
beta-clamp dimer; assembly 1 also includes nucleic-acid chains. Of 2,523 and 2,529 selected
sites, all 2,523 common sites are retained; A-E residues -2 through 370 supply 1,785
registration anchors (RMSD 1.387061 A).
The six 8VAQ-only sites are C371 and D364-368. Both entries report no mutation; selected
protein atoms have no alternate or partial occupancy. Their local mmCIF records list 27
(8VAL) and 20 (8VAQ) unobserved-or-zero-occupancy residue rows. The renderer omits DNA,
ADP, BeF, Mg, Zn, water, and all other atoms. The display goes open to closed once and remains
closed when the loader releases. Endpoints and registration constrain coordinates, not the
intermediate mechanism or kinetics.
Full endpoint omissions are in the leading
`output/replication_leading/render.json` artifact.
[Landeck et al.](https://doi.org/10.1016/j.jbc.2024.107166) report these states.

[5FKW](https://www.rcsb.org/structure/5FKW) supplies the leading-strand handoff: alpha A,
beta B-C, and epsilon D. It is a 7.30-A bound cryo-EM pose; the 732 positive-occupancy
C-alpha sites of B-C keep the handoff registered. Author chain P is the deposited primer and
its phosphate sets the existing primer-end pivot. The renderer omits P and all other DNA,
water, and ligands. A and D have 257 unobserved-or-zero-occupancy residue rows; selected
protein atoms have no alternate or partial occupancy. Alpha and epsilon are engineered
constructs with the deposited sequence differences.

For lagging synthesis, [5FKU](https://www.rcsb.org/structure/5FKU) is the DNA-free A-E
endpoint and [5FKV](https://www.rcsb.org/structure/5FKV) the DNA-bound A-E endpoint.
Their 2,211 common C-alpha sites are registered on the 732-site beta B-C ring
(RMSD 0.861267 A). Alpha is split at author residue 929 for restrained interpolation, so
the alpha tail and tau can move relative to the beta-registered core. The cycle reverses
the staged release from the bound endpoint; it does not claim reverse catalysis or a physical
release path. 5FKV primer phosphate P25 is the scene pivot. DNA, water, and all small
molecules are omitted. The deposits carry engineered A:A921L/M923L and
D:T183L/M185L/A186P/F187L substitutions. Tau is truncated to residues 500-643. The two
reference-only and eight start-only sites omitted from the interpolation are listed in the
lagging `output/replication_lagging/render.json` artifact. [Fernandez-Leiro et al.](https://doi.org/10.7554/eLife.11134)
report all three Pol III deposits.

## Chapter 6 maturation

[8OO6](https://www.rcsb.org/structure/8OO6) is the closed Pol I endpoint and
[8OOY](https://www.rcsb.org/structure/8OOY) the open endpoint. Each selects chain A from the
author-defined assembly and retains 604 sites; all are common. Anchors A325-714 and A776-928
provide 543 sites and RMSD 0.946632 A. The display runs open to closed to open once and
highlights A734-758; it does not establish a catalytic trajectory. Both deposits are 328-928
Klenow-region constructs with an N-terminal GPH expression tag at A325-327 before the native
328-928 segment, so the 5-prime nuclease domain is absent. The renderer
omits template, extending-primer, displaced-primer, magnesium, water, and every other atom.
Full endpoint omissions are in the maturation
`output/replication_maturation/render.json` artifact.
[Botto et al.](https://doi.org/10.1038/s41594-023-01071-y) report the paired states.

[2OWO](https://www.rcsb.org/structure/2OWO) assembly 1 supplies LigA A at a nicked
DNA-adenylate substrate. It retains 586 sites and has 85 unobserved-or-zero-occupancy residue
rows, no unobserved selected protein-atom rows, and no alternate or partial-occupancy protein
atoms. DNA B-D, OMC, AMP, zinc, sulfate, and water are omitted. LigA uses a rigid authored
arrival tilt. The local nick and sealing are explanatory drawing, not a deposited trajectory.
[Nandakumar et al.](https://doi.org/10.1016/j.molcel.2007.02.026) report the complex.

## Chapter 7 decatenation

[4I3H](https://www.rcsb.org/structure/4I3H) is a *Streptococcus pneumoniae* topoisomerase
IV proxy. A-B are two ParE-ParC55 fusion proteins, not full-length *E. coli* ParE and ParC
subunits. The 2,073-site selection omits both deposited DNA duplexes, magnesium, water,
linker, C-terminal tag, and all non-C-alpha atoms. It retains the deposition's missing-model
limits: 107 and 108 unobserved-or-zero-occupancy residue rows and 705 and 791 unobserved atom
rows for A and B. Each fusion has four deposited sequence conflicts at author residues 217,
460, 996, and 1257. The gate opening is an authored rigid hinge: A and B counter-rotate by
19 degrees about one deposited-contact axis and pivot. It is not a second experimental endpoint
or a measured gate trajectory. [Laponogov et al.](https://doi.org/10.1093/nar/gkt749) report
the three-gate structure.

## Interpretation boundary

The selected protein geometry, endpoint registration, construct limits, and documented omissions
are structural facts. DNA and RNA graphics, docking, transitions, protein tilts, the Topo IV
hinge, and every indicated reaction step are explanatory drawings. Coordinate-fidelity checks
remain separate from visual quality, encoded-media playback, and fresh-process reproduction.

[1EYG]: https://www.rcsb.org/structure/1EYG
[2OWO]: https://www.rcsb.org/structure/2OWO
[3B39]: https://www.rcsb.org/structure/3B39
[4I3H]: https://www.rcsb.org/structure/4I3H
[4MZ9]: https://www.rcsb.org/structure/4MZ9
[5FKU]: https://www.rcsb.org/structure/5FKU
[5FKV]: https://www.rcsb.org/structure/5FKV
[5FKW]: https://www.rcsb.org/structure/5FKW
[8OO6]: https://www.rcsb.org/structure/8OO6
[8OOY]: https://www.rcsb.org/structure/8OOY
[8VAL]: https://www.rcsb.org/structure/8VAL
[8VAQ]: https://www.rcsb.org/structure/8VAQ
