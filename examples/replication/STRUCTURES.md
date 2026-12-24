# Replication structure record

These notes describe the deposited protein geometry for chapters 3-7. The Rust
renderer retains the selected positive-occupancy protein C-alpha atoms. Drawn DNA,
RNA, labels and all protein arrivals, departures and movements are teaching
staging. They are not coordinate trajectories or measurements of rate.

Chapters 1 and 2 have their own records in
[replication_origin/README.md](../replication_origin/README.md#where-the-shapes-come-from)
and [replication_fork/README.md](../replication_fork/README.md#where-the-shapes-come-from).
The original mmCIF inputs remain separate from the rendered teaching geometry.

## Selection summary

| Chapter | Role | Deposit, author chains | Experiment; organism | C-alpha |
| --- | --- | --- | --- | ---: |
| 3 | SSB | [1EYG], A-D | 2.80 A X-ray; *E. coli* | 440 |
| 3 | DnaG primase | [3B39], A | 2.35 A X-ray; *E. coli* K-12 | 317 |
| 4 | Loader and clamp | [8VAM], A-G | 3.90 A cryo-EM; *E. coli* | 2,391 |
| 4 | Closed loader/clamp | [8VAR], A-G | 3.90 A cryo-EM; *E. coli* | 2,504 |
| 4 | Clamp handoff | [5FKW], B-C | 7.30 A cryo-EM; *E. coli* | 732 |
| 4-5 | Pol III alpha-beta-epsilon | [5FKW], A-D | 7.30 A cryo-EM; *E. coli* | 1,878 |
| 6 | Pol I Klenow region | [8OOY], A | 4.00 A cryo-EM; *E. coli* | 604 |
| 6 | LigA | [2OWO], A | 2.30 A X-ray; *E. coli* K-12 | 586 |
| 7 | Topo IV proxy | [4I3H], A-B | 3.70 A X-ray; *S. pneumoniae* | 2,073 |

## Chapter 3: priming

[1EYG](https://www.rcsb.org/structure/1EYG) is a chymotryptic SSB DNA-binding
domain with two bound single-stranded DNA fragments. The deposit's two assigned
assemblies are dimers. Author chains A-D, together in the deposited asymmetric
unit, provide the tetramer used in the illustration. The renderer omits DNA Q/R
and water. The flexible SSB tails are absent from this 116-residue chymotryptic
construct. The selected chains have 24 unobserved or zero-occupancy residue rows
and 193 unobserved atom rows. No selected atom has zero occupancy or an alternate
location. RCSB reports no mutation. The primary structure paper establishes a
tetramer wrapped by ssDNA, which motivates the gripping view. It does not show a
replication fork or SSB leaving the template.
[Raghunathan et al.](https://doi.org/10.1038/77943) provide the primary report.

[3B39](https://www.rcsb.org/structure/3B39) assembly 1 supplies DnaG catalytic
domain chain A at an ssDNA capture site. The deposited asymmetric unit also has
copy B with its separate DNA strand D. The renderer selects A and omits its DNA C
and water. The full N-terminal expression tag is Ser-Asn-Ala at author residues
108-110, with residues 109-110 modeled. The selected chain has five unobserved or
zero-occupancy residue rows and no unobserved atom rows, alternates or selected
zero-occupancy atoms. It also has an engineered Arg320Cys substitution. This is a
catalytic-domain construct. The growing RNA, full primosome, helicase contact and
primase motion are drawn. [Corn et al.](https://doi.org/10.1038/nsmb.1373) report
template capture and tracking, not a time-resolved RNA-synthesis sequence.

## Chapters 4 and 5: clamp and Pol III

[8VAM](https://www.rcsb.org/structure/8VAM) supplies the semi-open loader-clamp
state. [8VAR](https://www.rcsb.org/structure/8VAR) supplies the closed complex at
a primer-template junction. In each, A is delta, B-D are DnaX tau fragments, E is
delta-prime and F-G are the beta-clamp dimer. Drawn DNA replaces the deposited
substrate. The renderer omits DNA, ADP, beryllium fluoride, magnesium and zinc.
Both deposits report no mutations. Their selected protein atoms have no alternate
locations or partial occupancies. They include N-terminal expression tags on B-G.
8VAM has 145 unobserved or zero-occupancy residue rows, including 121 in G. 8VAR
has 42 such rows and two unobserved atom rows in D. The staged crossfade, ring
closure, loader release and clamp movement are teaching devices. The deposits are
endpoint structures. [Landeck et al.](https://doi.org/10.1016/j.jbc.2024.107166)
report the clamp-loading states and their relation to a primer-template junction.
In 8VAR, the short deposited H strand is the primer; it is omitted from the
rendered protein-only source.

[5FKW](https://www.rcsb.org/structure/5FKW) supplies alpha A, beta-clamp chains
B-C and epsilon D. Its duplex components locate the protein-DNA interface and
are omitted from the sphere drawing; the primer is author chain P. The entry is a
low-resolution frozen pose.
It has 257 unobserved or zero-occupancy residue rows across A and D. The selected
protein atoms have no alternate locations or partial occupancies. The 732 positive-
occupancy C-alpha atoms of B-C make the isolated clamp handoff. It retains the exact
5FKW camera and primer-end pivot used by the complete Pol III pose, so the clamp
does not move when the rest of Pol III appears. Alpha and epsilon are engineered
constructs with the six deposited sequence differences. The clip's rightward leading
synthesis and leftward lagging synthesis are authored states, not an interpolation
of 5FKW. [Fernandez-Leiro et al.](https://doi.org/10.7554/eLife.11134) provide the
structure report.

## Chapter 6: maturation

[8OOY](https://www.rcsb.org/structure/8OOY) is an *E. coli* Pol I open state with
template, extending-primer and displaced-primer components. The renderer keeps
protein A and omits these nucleic acids and magnesium. Chain A has no unobserved
or zero-occupancy residue or atom rows, alternate locations or partial occupancy.
It includes the three-residue expression tag at author positions 325-327. The
selected construct is the 328-928 Klenow region, so it lacks Pol I's N-terminal
5-prime nuclease domain. The drawn RNA flap, its removal and the advancing DNA
boundary establish the teaching mechanism.
[Botto et al.](https://doi.org/10.1038/s41594-023-01071-y)
report this displacement state.

[2OWO](https://www.rcsb.org/structure/2OWO) assembly 1 contains one LigA, author
chain A, at a nicked DNA-adenylate substrate. The drawing keeps A and omits DNA
chains B-D, OMC on author chain C, AMP with label chain E and author chain D, zinc,
sulfate and water. The selected chain has 85 unobserved or zero-occupancy residue
rows. It has no unobserved protein atom rows, alternate locations or
partial-occupancy protein atoms. The local nick and its sealing are authored states.
[Nandakumar et al.](https://doi.org/10.1016/j.molcel.2007.02.026) report the
adenylated nick complex.

## Chapter 7: decatenation

[4I3H](https://www.rcsb.org/structure/4I3H) is a *Streptococcus pneumoniae*
topoisomerase IV proxy. Chains A-B are two ParE-ParC55 fusion proteins, rather
than separate full-length *E. coli* ParE and ParC subunits. The renderer omits
both deposited DNA duplexes, magnesium, water, the linker and C-terminal tag.
The selected chains have 107 and 108 unobserved or zero-occupancy residue rows,
and 705 and 791 unobserved atom rows, for A and B respectively. They have no
alternate locations or selected zero-occupancy atoms. Each fusion chain has four
deposited sequence conflicts at author residues 217, 460, 996 and 1257. The
associated second duplex is not an observed
strand-passage trajectory. Gate opening, transport, resealing and separation of
linked daughter circles are therefore labeled schematic staging. The source
structure describes three gates and associated DNA.
[Laponogov et al.](https://doi.org/10.1093/nar/gkt749) provide the primary report.

## Interpretation boundary

The selected protein geometry and documented omissions are structural facts. DNA
and RNA graphics, protein placement on a classroom substrate, transitions among
structures and every indicated reaction step are explanatory drawings. Each
chapter identifies those distinctions beside its animation.

[1EYG]: https://www.rcsb.org/structure/1EYG
[3B39]: https://www.rcsb.org/structure/3B39
[8VAM]: https://www.rcsb.org/structure/8VAM
[8VAR]: https://www.rcsb.org/structure/8VAR
[5FKW]: https://www.rcsb.org/structure/5FKW
[8OOY]: https://www.rcsb.org/structure/8OOY
[2OWO]: https://www.rcsb.org/structure/2OWO
[4I3H]: https://www.rcsb.org/structure/4I3H
