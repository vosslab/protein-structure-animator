# Gerstein Lab's MolMovDB

**Use MolMovDB to find a motion worth teaching and the structures that show it.** Start with
the [Protein Motions catalogue](http://www.molmovdb.org/cgi-bin/browse.cgi), find a protein
by name and follow **motion** to its description, PDB entries and papers. Check the original
structures at RCSB and build the animation locally. The catalogue remains useful even when a
movie is missing.

## What the database offers

Mark Gerstein's group at Yale created the Database of Macromolecular Motions. The
[site](http://www2.molmovdb.org/) also calls it the Database of Macromolecular Movements.
It covers proteins and nucleic acids. A **motion** report describes what moves, the evidence
and how the change is classified. A hinge lets a domain swing, while shear lets adjacent surfaces
slide past each other. That distinction helps us decide what to hold still and where to put the camera.
See [Gerstein and Krebs, 1998](https://pmc.ncbi.nlm.nih.gov/articles/PMC147832/).

A **morph** is a particular model of the change. The [Morph Server](http://molmovdb.org/morph/)
interpolates between two sets of coordinates. The collection includes automatic and user
submissions alongside curated reports. The lab also developed tools for predicting motion from
a single structure. Neither interpolation nor prediction establishes the path or the rate of a
reaction. See [Echols et al., 2003](https://pmc.ncbi.nlm.nih.gov/articles/PMC165551/) and
[Flores et al., 2006](https://pmc.ncbi.nlm.nih.gov/articles/PMC1347409/).

## Has the database moved?

As of 2026-12-24, we found no announced successor. The
[lab's tool directory](https://info.gersteinlab.org/Resources), last edited in May 2025,
still links to [MolMovDB](http://www.molmovdb.org/) as a maintained portal. The lab's
[motion publications](https://papers.gersteinlab.org/subject/motions/) and
[public software](https://github.com/orgs/gersteinlab/repositories) identify no replacement.

The older HTTP addresses serve different parts of the same resource. In our check, the
`www2` home page linked to the catalogue on `www`, which linked to reports on `www0`.
The catalogue path on `www2` returned a maintenance notice. The Taq polymerase report worked,
but its morph page reported a missing entry despite returning HTTP 200. The GroEL archive
downloaded successfully. We did not test new job submissions. The lab
[warned in 2020](https://faq.gersteinlab.org/2020/09/03/server-errors-on-molmovdb/) that
server rollbacks could lose submissions. Keep builds independent of the service.

## Taq polymerase

The [taqpol report](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=taqpol) points to
[open 2KTQ](https://www.rcsb.org/structure/2KTQ) and [closed 3KTQ](https://www.rcsb.org/structure/3KTQ).
Both contain the large fragment of *Thermus aquaticus* DNA polymerase I, DNA and a nucleotide
analog. [Li et al., 1998](https://pmc.ncbi.nlm.nih.gov/articles/PMC1171095/) describe the fingers
closing. A useful close-up would hold the palm steady and show the fingers approach it. We
measured the distance between the C-alpha atoms of Asp610 and Arg660 in author chain A.
They are 21.5 angstroms apart in 2KTQ and 13.5 in 3KTQ. Rotating the camera alone cannot
change that distance.

**Check the residue mapping first.** Both mmCIF files call the protein author chain A and
label chain C. [motion_sites.py](../../protein_animator/motion_sites.py) matches author chain,
`label_seq_id` and residue type. The default matcher finds 34 pairs, all with different author
numbers. We found 527 candidate sites with matching author numbers, insertion codes and residue
types. Their label positions differ by two throughout. For example, Asp610 has label 316 in
2KTQ and 318 in 3KTQ. Align the sequences and review the correspondence before interpolation.
Preserve gaps such as the missing Val649 in 2KTQ.

Author numbers alone would also fail on some pairs. In our
[SSB example](../../examples/replication/STRUCTURES.md#chapter-3-priming), equivalent sites
share label positions, but the author numbers differ by 1,000 to 4,000 depending on the chain.
The Taq pair is a candidate for a separate lesson. Our
[Pol I scene](../../examples/replication/STRUCTURES.md#chapter-6-maturation) uses *E. coli*
8OO6 and 8OOY.

## GroEL coordinate archive

The [GroEL gallery](http://www.molmovdb.org/movies/chaperonin/) links directly to
[interpolated PDB frames](http://www.molmovdb.org/movies/chaperonin/ff.tar.gz).
We read 30 files, `ff0.pdb` through `ff29.pdb`. Sort the suffix numerically. Each has the same
7,336 C-alpha sites across chains A-N. Identify them by chain and residue because all C-alpha
atom serials are zero.

The authors describe a morph between [1AON](https://www.rcsb.org/structure/1AON) and
[1DER](https://www.rcsb.org/structure/removed/1DER) that omits GroES and nucleotides. RCSB
superseded 1DER with [1KP8](https://www.rcsb.org/structure/1KP8) in 2003. Use the archive to
explore how the rings change shape. It cannot show ATP turnover or GroES binding. Our
[GroEL rotation](../../examples/groel_rotation/README.md) turns a fixed 1OEL assembly.
Before redistributing material, check the lab's
[terms and citation instructions](http://www2.molmovdb.org/help/#copyright).

## Applying this to replication

The [topoisomerase report](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=topo) pairs
[1D6M](https://www.rcsb.org/structure/1D6M) with [1I7D](https://www.rcsb.org/structure/1I7D).
These are *E. coli* type IA topoisomerase III structures. The DNA-bound structure contains an
inactive mutant in a noncovalent complex. It can illustrate DNA recognition. It cannot supply
the nick and controlled rotation in our [human type IB lesson](../../examples/replication/TYPE_IB.md).

For a new pair, confirm the organism, construct, assembly, ligands and missing residues. Pick a
stable region for alignment and check that the moving part is visible with the camera fixed.
The [replication close-ups](../../examples/replication/README.md#watch-the-proteins-move) use
five locally interpolated pairs and three authored hinges. The
[hexokinase example](../../examples/hexokinase_closure/README.md) uses [ChimeraX](CHIMERAX.md)
for an internal-coordinate morph. Both workflows preserve the source structures and identify the
parts of the motion we supplied for teaching.
