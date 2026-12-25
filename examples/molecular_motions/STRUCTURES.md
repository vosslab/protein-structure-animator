# Structures behind the motions

Seven studies start from the historical MolMovDB catalogue reports linked below. Ribosome,
nucleosome and proteasome extend the approach to newer structural studies. The catalogue and
its separate morph archives provide historical context. The teaching animations use local
preparations of the deposited coordinates.
[Gerstein and Krebs, 1998](https://papers.gersteinlab.org/e-print/molmovdb-nar-html/),
[MOLMOVDB.md](../../docs/tools/MOLMOVDB.md).

Residue numbers are author numbers unless specified. Measurements describe the selected models
in three dimensions. Rigid registration establishes a common frame of reference with no
reflection. Intermediate poses, comparison order and hold lengths are teaching choices.
Each study's `render.json` reports the selections, omissions, measurements and input hashes
for that run. See [README.md](README.md) for the build and [MOTIONS.md](../../docs/animations/MOTIONS.md)
for the classroom gallery.

## Hemoglobin

Human deoxy 2DN2 already contains two alpha-beta dimers. Oxy 2DN1 has one dimer in the
asymmetric unit, so use biological assembly 1 to obtain the second. The historical featured
morph uses deoxy 4HHB and carbonmonoxy 2HCO. The teaching pair compares oxygenation states of
the full tetramer from Park and colleagues' study.
[MolMovDB hemoglobin](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=hb),
[2DN2](https://www.rcsb.org/structure/2DN2), [2DN1](https://www.rcsb.org/structure/2DN1),
[Park et al., 2006](https://doi.org/10.1016/j.jmb.2006.05.036).

Fit oxy onto deoxy using the 285 common C&alpha; atoms of the A/B dimer, with 0.93 &Aring;
RMSD. Oxy A-2/B-2 then corresponds to deoxy C/D. After the anchor fit, the second dimer's
best-fit rotation between endpoints is 14.1&deg;. At the alpha-1/beta-2 interface, Tyr42 OH
to Asp99 OD1 opens from 2.51 to 7.96 &Aring; while Asp94 OD2 to Asn102 ND2 closes from 7.08
to 2.83 &Aring;. The short distances are consistent with the two states' hydrogen-bond
contacts. [Thom et al., Fig. 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3579210/#F3).

The overview uses a C&alpha; trace and retains all four hemes. The interface inset selects
the measured side chains. The interpolation omits the four deoxy Val1 C&alpha; sites missing
in oxy. Water and oxy methylbenzene are outside the display selection. All four oxygen
molecules appear in their deposited positions on the oxy hold. The reveal leaves the
order of oxygen binding open.

## GroEL

The 1AON structure contains both the uncapped trans heptamer (H-N) and the cis heptamer
(A-G) capped by GroES (O-U), with seven ADP and seven Mg sites on cis. The original paper
estimates that the cis chamber has about twice the volume. The MolMovDB single-chain
featured morph uses 1AON and 1OEL. Its separate double-ring archive compares 1AON with
1DER (since superseded by 1KP8) and omits GroES and nucleotides. Our comparison uses the
two rings from 1AON. [MolMovDB GroEL](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=groel),
[Double-ring archive](http://www.molmovdb.org/movies/chaperonin/),
[1AON](https://www.rcsb.org/structure/1AON), [Xu et al., 1997](https://doi.org/10.1038/41944).

Fit the intact trans base to cis on 1,701 equatorial C&alpha; sites (residues 6-133 and
409-523), pairing I/J/K/L/M/N/H with A/G/F/E/D/C/B. This fit places both chamber mouths
up with 3.53 &Aring; RMSD. At aligned trans chain I and cis chain A, the midpoint of the
Leu234 and Leu237 C&alpha; atoms rises 18.5 &Aring;. The centered clearance diameter at
40 &Aring; above the equatorial anchor centroid is 42.4 &Aring; in trans and 57.3 &Aring;
in cis. This section measure is twice the distance from the axis to the nearest boundary
among modeled GroEL heavy-atom van der Waals spheres.

The side cutaway keeps trans I/J/K/L and cis A/G/F/E and exposes the chamber.
The cis hold includes all seven GroES chains and the four ADP/Mg sites of the retained
GroEL subunits. The axial comparison isolates the seven apical domains. The C&alpha;
traces use observed positions, through GroEL 525 and GroES 97. These poses coexist in the
same crystal structure. The illustrated ring interpolation describes a shape difference,
with cap binding and client folding left to other evidence.

## Uracil-DNA glycosylase

Compare DNA-free human UDG in 1AKZ with the already-flipped substrate analog in 1EMH and
the bound products in 1EMJ. The historical morph uses DNA-bound 1SSP and DNA-free 1AKZ.
The three models share the same UDG construct A:82-304, with both DNA strands on author
chains B and C in the bound models. All three structures have unique protein atom sites
and full occupancies. [MolMovDB UDG](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=udgase),
[1AKZ](https://www.rcsb.org/structure/1AKZ), [1EMH](https://www.rcsb.org/structure/1EMH),
[1EMJ](https://www.rcsb.org/structure/1EMJ), [Parikh et al., 2000](https://pmc.ncbi.nlm.nih.gov/articles/PMC25785/).

Register on 20 central-sheet C&alpha; sites in A:139-143, 200-204, 241-245 and 262-266,
with 1EMH fixed. The A:Asp145 to A:His268 C&alpha; span is 13.48 &Aring; in 1AKZ,
11.17 &Aring; in 1EMH and 11.06 &Aring; in 1EMJ. The pocket closes across the free-to-bound
comparison, and the two bound proteins have closely matching pocket geometry.
[Parikh et al., 1998](https://pubmed.ncbi.nlm.nih.gov/9724657/).

The [uracil_excision.svg](../../docs/figures/uracil_excision.svg) schematic shows native
hydrolysis of the deoxyribose C1&#8242;-uracil N1 bond. In 1EMH, B:P2U5 has a resistant
C1&#8242;-C5 bond (1.55 &Aring;). In 1EMJ, the abasic B:ASU5 came from a 4&#8242;-thio
analog and the detached A:URA55 still occupies the pocket. The two structures trap
different analog systems. Both retain the flanking phosphodiester links from B:DT4 O3&#8242;
to B:5 P and B:5 O3&#8242; to B:DA6 P, approximately 1.60-1.62 &Aring; throughout. The
crystallographic poses omit the paired starting uracil and the flip path. The overview
uses a protein C&alpha; trace, both modeled DNA strands and the detached product, omitting
water. The bound-state close-up isolates the lesion and its flanking links.
[P2U](https://www.rcsb.org/ligand/P2U), [ASU](https://www.rcsb.org/ligand/ASU),
[Native bond chemistry](https://pmc.ncbi.nlm.nih.gov/articles/PMC3039872/).

Native UDG leaves an intact DNA backbone at the abasic site. Type IB Top1 makes a
single-strand backbone nick with the base-sugar bonds intact. [TYPE_IB.md](../replication/TYPE_IB.md).

## Ribosome

4V9D contains two separate bacterial 70S assemblies from one crystal. Assembly 2 has
classical P/P tRNA-Phe (author BV). Assembly 1 has rotated P/E tRNA-Phe (AV) and ribosome
recycling factor (RRF, AY). Both contain deacylated tRNA and mRNA. The first letter gives the
anticodon's 30S site, the second gives the acceptor end's 50S site. The pair comes from a
recycling study and the hybrid pose is RRF-stabilized. [4V9D](https://www.rcsb.org/structure/4V9D),
[Dunkle et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21596992/).

Register the rotated particle on 944 shared 16S phosphorus positions at residues 20-550,
570-885 and 1402-1498 (1.38 &Aring; RMSD), excluding the swiveling head. In this 30S frame,
the best-fit rotation of the 23S core is 9.26&deg; when the flexible L1 and L11 arms are
excluded. The tRNA anticodon G34-A35-A36 remains paired with the same mRNA P codon. Its
C1&#8242; sites shift 1.07-1.66 &Aring;, while the A76 C1&#8242; site at the acceptor tip
shifts 47.49 &Aring;. The C75 N4 to 23S G2251 O6 distance is 2.85 &Aring; in P/P.
A76 O3&#8242; approaches 23S C2394 N3 to within 2.85 &Aring; in P/E.
[Dunkle et al., Figs. 1-3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3176341/).

Keep the multicharacter chain identifiers in mmCIF. The polymer overview retains the
C&alpha;, P and C1&#8242; sites of both subunits, tRNA, mRNA and RRF where present. Solvent
and ions are outside the selection. Model gaps include 23S residues 886-891 in both
particles. The L1 arm is visible through 23S rRNA coordinates. The close-up isolates
the modeled heavy atoms of tRNA and mRNA, highlighting the anticodon, P codon and CCA end.

## Nucleosome

The three cryo-EM classes show the Xenopus histone octamer with Widom 601 DNA. Assembly 1
uses chains A-J in each deposit, with one modeled conformation per site. Classes 1, 3 and
4 model 147, 137 and 133 DNA base pairs, respectively. Class 4 has weaker density at the
detached end and leaves more of that tip unresolved. The order of the three views illustrates
differences across the classes. [6ESF](https://www.rcsb.org/structure/6ESF),
[6ESH](https://www.rcsb.org/structure/6ESH), [6ESI](https://www.rcsb.org/structure/6ESI),
[Bilokapic et al., 2018](https://doi.org/10.1038/s41594-017-0005-5).

Register classes 3 and 4 to class 1 on 268 common wrapped-side C&alpha; sites in B:25-101,
G:16-117 and H:33-121. The class 3 midpoint of the DNA pair at I:-63 / J:+63 moves
17.73 &Aring; relative to class 1, measured between the midpoints of its two C1&#8242; atoms
in the registered frame. Class 4 leaves pair -63 unresolved, so its overview marks the
last modeled pair at the lifting end, I:-59 / J:+59. The wrapped-side pair at
I:+73 / J:-73 moves 1.50 &Aring; in class 3.

The neighboring dimer is H2A chain C and H2B chain D. The D:47-51 H2B L1 loop C&alpha;
centroid shifts 5.11 &Aring; between classes 3 and 4, with a 4.61 &Aring; component toward
the class 3 DNA contact window. The common C/D dimer C&alpha; centroid moves just
0.53 &Aring;. The closest separation between D:47-51 C&alpha; and DNA C1&#8242; in pairs
-58 through -52 drops from 9.13 to 6.44 &Aring;. This coarse readout illustrates a local
DNA-facing rearrangement. The whole view keeps each model's own coverage, including the
gaps in the histone tails and DNA ends.
[Bilokapic et al., Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5800490/).

## Proteasome

6MSG and 6MSK model a human 20S core with one 19S cap and a threaded substrate. The
E\_C1 pose represents translocation initiation with a closed core gate. The E\_D2 pose
represents processive translocation with an open gate. The published class series includes
E\_C2 and E\_D1 between the selected poses. Both models trace unknown-sequence residues of
the engineered substrate, so the 24 and 36 modeled positions give no sequence register
or step length across the cut. [6MSG](https://www.rcsb.org/structure/6MSG),
[6MSK](https://www.rcsb.org/structure/6MSK), [Dong et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6370054/).

Register 6MSK to 6MSG on 2,886 common C&alpha; sites from both core beta rings (0.51 &Aring;
RMSD), retaining each pose's alpha-ring gate geometry. The pore-1 readout is the shortest
heavy-atom separation between a motif triad and the substrate. Rpt1 A:248-250 approaches
from 16.67 to 3.03 &Aring; and Rpt2 B:258-260 from 9.23 to 2.42 &Aring;. Rpt4 E:206-208
recedes from 2.76 to 10.47 &Aring;. Rpt3, Rpt5 and Rpt6 remain engaged. The distances
describe the model geometry. The engagement assignments follow the study.
[Dong et al., Fig. 2c](https://pmc.ncbi.nlm.nih.gov/articles/PMC6370054/#F2).

The cutaway exposes the substrate and pore-1 loops by removing foreground context. The
substrate and all six nine-residue loop windows retain their heavy atoms. Other protein
context is C&alpha; only. Nucleotide and ion ligands and the deposited ubiquitin are outside
the grip view. The separate ubiquitin illustration distinguishes a recognition tag from the
threaded polypeptide. 6MSG models a ubiquitin by Rpn11 with no modeled covalent connection to
the substrate. 6MSK has no modeled ubiquitin. The cut leaves processing kinetics and substrate
degradation to other evidence.

## Taq polymerase

2KTQ and 3KTQ are the historical open and closed pair for Klentaq1, the large fragment of
*Thermus aquaticus* DNA polymerase I. Both contain primer-template DNA, an incorporated
ddCMP at primer B:112 and an incoming ddCTP (DCT, A:113) in the active site. The incoming
analog is present at 30% modeled occupancy in open and 100% in closed. The open
triphosphate density is patchy.
[MolMovDB Taq polymerase](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=taqpol),
[2KTQ](https://www.rcsb.org/structure/2KTQ), [3KTQ](https://www.rcsb.org/structure/3KTQ),
[Li et al., 1998](https://pmc.ncbi.nlm.nih.gov/articles/PMC1171095/).

Register closed to open on 30 palm C&alpha; atoms in A:604-612, 778-792 and 819-824
(0.22 &Aring; RMSD). The Asp610 to Arg660 C&alpha; span falls from 21.55 to 13.53 &Aring;.
The 27 ddCTP heavy atoms have 0.67 &Aring; RMS displacement after the fit. In the closed
pose, ddCTP pairs with template G204. The analog stays separate from the primer in both poses.

Match the 527 protein C&alpha; sites by author residue number, accounting for the two-residue
offset in label numbering. Preserve the open-model trace gap at 645-654. The common display
also excludes closed-only protein 293-294 and open-only 832. Match template D:204-216 in
open to C:204-216 in closed. Omit the extra closed template A203 and unmatched G204 phosphate
atoms along with Mg and water. The interpolation illustrates fingers closure over the analog.

## LacI

The MolMovDB allostery report lists both comparison poses. 1LBG supplies C&alpha;-only
protein and a synthetic symmetric operator duplex. 1LBH contains the IPTG-bound tetramer.
The comparison selects the author A/B dimer in each structure, with one operator duplex in
1LBG and both associated IPTGs in 1LBH. IPTG is a synthetic inducer that reduces operator
affinity. [MolMovDB LacI](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=lacrallo),
[1LBG](https://www.rcsb.org/structure/1LBG), [1LBH](https://www.rcsb.org/structure/1LBH),
[Lewis et al., 1996](https://pubmed.ncbi.nlm.nih.gov/8638105/).

Fit 1LBH onto 1LBG on 160 C&alpha; positions across the two C-terminal regulatory core
subdomains (0.91 &Aring; RMSD). The N-terminal core centroids shift 1.84 and 1.85 &Aring;.
The cross-dimer A:Gln117 to B:Arg118 C&alpha; gap decreases from 14.79 to 9.01 &Aring;.
In that registered comparison, each IPTG lies at least 33 &Aring; from the nearest operator
heavy atom in the other model. IPTG binds in the core, away from the DNA-binding headpieces.
[Lewis et al., Figs. 5 and 9](https://doi.org/10.1126/science.271.5253.1247).

The two protein traces have the same resolution of representation. Residues 1-61,
including the headpiece and hinge, are unresolved in 1LBH. The 1LBG protein coordinates
support comparison of headpiece placement with DNA, while side-chain contacts require
other evidence. The cut leaves ligand exchange and the conformation of the unresolved
headpieces open.

## SERCA

Compare rabbit SERCA1a from 1SU4, the calcium-loaded E1 monomer, with 3B9B, an E2-BeF
phosphoenzyme mimic. The MolMovDB report features a different series beginning at 1SU4.
The selected comparison skips the occluded E1 phosphoenzyme.
[MolMovDB calcium pump](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=capump),
[1SU4](https://www.rcsb.org/structure/1SU4), [3B9B](https://www.rcsb.org/structure/3B9B),
[Toyoshima et al., 2000](https://pubmed.ncbi.nlm.nih.gov/10864315/).

Fit 3B9B to 1SU4 on 76 chain A C&alpha; positions from the shared M7-M10 membrane scaffold
(0.63 &Aring; RMSD). The overview shows the computed PDBTM membrane boundaries with
schematic lipids. The inset is rotated 98 degrees about the membrane normal relative to
the overview. Both cameras stay fixed across the two poses and use the cytosol-facing
normal as up. The Glu309 C&alpha; displacement on M4 has a 4.47 &Aring; component toward
the sarcoplasmic reticulum lumen along that normal. Olesen and colleagues identify the
lumen-facing exit in the E2P mimic from their comparison to 3BA6. The clearance in the
classroom view is illustrative.
[PDBTM 1SU4](https://pdbtm.unitmp.org/entry/1su4),
[Olesen et al., Fig. 4](https://doi.org/10.1038/nature06418).

The overview colors the actuator domain A rose (residues 1-40 and 115-241), the
nucleotide-binding domain N blue (357-602) and the phosphorylation domain P teal (300-356
and 603-738). A couples chemical changes in the headpiece to membrane rearrangements,
N binds ATP and P carries the phosphorylation site at Asp351.
[Aguayo-Ortiz and Espinoza-Fonseca, Sections 2 and 6.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7313052/).

The Thr181 to Asp351 C&alpha; span contracts from 32.96 to 10.71 &Aring;. Orange highlights
M4 (289-329), including the part that overlaps the P color range.

The local inset uses slimmer C&alpha; spheres for neighboring segments and fades them
during the explanation holds. The bright green calcium centers at sites II and I (1SU4
A:995 and A:996) are 5.95 &Aring; apart in three dimensions. The violet marker is magnesium
near the lumen-facing exit (3B9B A:997). Each ion stays in its deposited position within
its pose. The cut shows no ion transit. The display omits water, sodium, catalytic Mg and
the A:998 beryllium fluoride mimic at Asp351. Both models supply a continuous C&alpha;
trace. An Ala87 carbonyl carbon in 3B9B has zero occupancy and is outside the observed
selection.

## Adenylate kinase

The 4AKE open and 1AKE closed pair occurs in MolMovDB as a related morph in reverse order.
The teaching comparison follows one wild-type *E. coli* polypeptide, author chain A, in both
poses. Closed 1AKE carries the bisubstrate inhibitor Ap5A, which spans the ATP and AMP
sites. [MolMovDB adenylate kinase](http://www0.molmovdb.org/cgi-bin/motion.cgi?ID=adk),
[4AKE](https://www.rcsb.org/structure/4AKE), [1AKE](https://www.rcsb.org/structure/1AKE),
[M&uuml;ller et al., 1996](https://pubmed.ncbi.nlm.nih.gov/8805521/).

Fit open onto closed using the 133 C&alpha; sites of the CORE (1-29, 68-117 and 161-214),
with 1.55 &Aring; RMSD. The geometric C&alpha; centroid of the AMP-binding domain (30-67)
approaches the CORE centroid from 21.95 to 18.35 &Aring;. The ATP-binding LID (118-160)
centroid approaches from 30.15 to 20.95 &Aring;. These spans describe domain approach.
[Whitford et al., Fig. 1 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2561047/).

The C&alpha; trace leaves out other protein atoms, including Arg167 side-chain alternatives,
and the selection excludes chain B and water. For chain A Ap5A in 1AKE (A:215, label asym C),
keep the 50 shared heavy atoms and seven alternate B positions. This gives a 1.65 &Aring;
PD-O3D distance at phosphate 4, compared with 2.13 &Aring; in alternate A. The inhibitor
appears in its deposited bound position during the closed hold. The interpolation and reveal
leave the order and timing of ligand binding open.
[AP5 component](https://www.rcsb.org/ligand/AP5),
[M&uuml;ller and Schulz, 1992](https://www.sciencedirect.com/science/article/pii/0022283692905825).
