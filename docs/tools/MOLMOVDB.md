# Gerstein Lab's MolMovDB

**Use MolMovDB to find a motion worth teaching and the structures that show it.** Start with
the [Protein Motions catalogue](http://www.molmovdb.org/cgi-bin/browse.cgi). Find a protein by
name and follow **motion** to its description, PDB entries and papers. Verify the experimental
assemblies and residue correspondence in the original deposits before building locally.

See the [ten watchable motion studies](../animations/MOTIONS.md) and their
[coordinate choices](../../examples/molecular_motions/STRUCTURES.md). Seven studies started
from historical reports for [hemoglobin](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=hb),
[GroEL](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=groel),
[uracil-DNA glycosylase](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=udgase),
[Taq polymerase](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=taqpol),
[LacI](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=lacrallo),
[SERCA](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=capump) and
[adenylate kinase](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=adk).
The ribosome, nucleosome and proteasome studies extend the same approach with experimental
structures chosen from the primary literature. All ten build locally using PDB deposits.

## What the database offers

Mark Gerstein's group at Yale created the Database of Macromolecular Motions. The
[site](http://www2.molmovdb.org/) also calls it the Database of Macromolecular Movements.
It covers proteins and nucleic acids. A **motion** report describes what moves, the evidence
and how the change is classified. A hinge lets a domain swing, while shear lets adjacent surfaces
slide past each other. That distinction helps us decide what to hold still and where to put the
camera.
See [Gerstein and Krebs, 1998](https://pmc.ncbi.nlm.nih.gov/articles/PMC147832/).

A **morph** is a model of the change. The lab's [Morph Server](http://molmovdb.org/morph/) was
designed to interpolate between two sets of coordinates. The collection includes automatic
and user submissions alongside curated reports. The lab also developed tools for predicting
motion from a single structure. Interpolated frames and predicted modes illustrate possible
changes in shape. The experimental structures constrain the poses, while the actual path
and rate of a reaction require separate evidence. See
[Echols et al., 2003](https://pmc.ncbi.nlm.nih.gov/articles/PMC165551/) and
[Flores et al., 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1347409/).

## Access and attribution

On 2026-12-24, the HTTP catalogue on `www` and all seven reports linked above on `www0` returned
their content. The catalogue path on `www2` showed a maintenance notice. Eleven checked morph
links, including Taq polymerase, returned HTTP 200 with a missing-entry message. The GroEL
coordinate archive downloaded successfully. The lab documented lost submissions after server
rollbacks in 2020.
[Lab tool directory](https://info.gersteinlab.org/Resources) and
[server notice](https://faq.gersteinlab.org/2020/09/03/server-errors-on-molmovdb/).

Cite the historical report when it informed the choice of motion, and cite the PDB deposits
and primary papers for the displayed coordinates. Follow the lab's terms when reusing its
movies or coordinates.
[MolMovDB citation and rights instructions](http://www2.molmovdb.org/help/#copyright).

## Taq polymerase

The local Taq study uses the two endpoints featured in the historical report. It aligns the
palm and interpolates a shared C-alpha trace to show the fingers closing around ddCTP, which is
already present in both structures. The C-alpha distance from Asp610 to Arg660 is 21.5 angstroms
in the open structure and 13.5 angstroms in the closed structure.
[Open 2KTQ](https://www.rcsb.org/structure/2KTQ), [closed 3KTQ](https://www.rcsb.org/structure/3KTQ)
and [Li et al., 1998](https://pmc.ncbi.nlm.nih.gov/articles/PMC1171095/).

Check the residue mapping before interpolating. Both files call the protein author chain A
and label chain C. The closed sequence has two extra residues at the N terminus, so Asp610
has `label_seq_id` 316 in 2KTQ and 318 in 3KTQ. The local builder uses audited author numbering
and residue identities for the 527 shared C-alpha sites. It leaves a break in the trace where
2KTQ lacks residues 645-654. [build_motion_taq.py](../../builders/build_motion_taq.py).

The appropriate mapping varies by pair. In the
[SSB example](../../examples/replication/STRUCTURES.md#chapter-3-priming), equivalent sites share
label positions and their author numbers differ by 1,000 to 4,000 depending on the chain.

## GroEL coordinate archive

The historical report features a single-chain morph from 1AON A to 1OEL A. The separate
double-ring archive uses 1AON and 1DER. Its authors removed GroES and nucleotides when
preparing the shared coordinates. The archive contains 30 PDB frames,
`ff0.pdb` through `ff29.pdb`. Sort the suffix numerically and identify the 7,336 C-alpha
sites by chain and residue because the atom serials are zero.
[GroEL gallery and methods](http://www.molmovdb.org/movies/chaperonin/),
[coordinate archive](http://www.molmovdb.org/movies/chaperonin/ff.tar.gz) and
[1DER supersession record](https://www.rcsb.org/structure/removed/1DER).

The local chamber study compares the uncapped trans and GroES-capped cis rings that coexist
in the original 1AON deposit. Its cis side view shows GroES and selected ADP/Mg sites at
deposited positions. The illustrative interpolation compares chamber shapes from the same
experimental snapshot.
[1AON deposit](https://www.rcsb.org/structure/1AON) and
[Xu, Horwich and Sigler, 1997](https://doi.org/10.1038/41944).

## Applying this to replication

The [topoisomerase report](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=topo) pairs
[1D6M](https://www.rcsb.org/structure/1D6M) with [1I7D](https://www.rcsb.org/structure/1I7D).
These are *E. coli* type IA topoisomerase III structures. The DNA-bound structure contains an
inactive mutant in a noncovalent complex and can illustrate DNA recognition. See the
[human type IB lesson](../../examples/replication/TYPE_IB.md) for the nick and controlled rotation.

For a new pair, confirm the organism, construct, assembly, ligands and missing residues. Pick a
stable region for alignment and check that the moving part is visible with the camera fixed.
The [replication close-ups](../../examples/replication/README.md#watch-the-proteins-move) use
five locally interpolated pairs and three authored hinges. The
[hexokinase example](../../examples/hexokinase_closure/README.md) uses [ChimeraX](CHIMERAX.md)
for an internal-coordinate morph. Both workflows preserve the source structures and identify the
parts of the motion we supplied for teaching.
