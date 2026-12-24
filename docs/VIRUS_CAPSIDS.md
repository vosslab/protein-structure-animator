# Icosahedral virus capsid atlas

A satellite tobacco mosaic virus shell fits 60 coat chains around twelve fivefold
vertices. Giant virus shells keep the same twelve vertices and add thousands of sites
between them. The triangulation number, `T`, measures how much triangular lattice fits
between the vertices. This atlas pairs the geometry with experimental virus structures.
[STMV crystal structure](https://www.rcsb.org/structure/1A34),
[giant virus capsid geometries](https://pmc.ncbi.nlm.nih.gov/articles/PMC8328511/)

[Class I](#class-i-straight-steps) &middot; [Class II, including T=12](#class-ii-equal-steps)
&middot; [Class III, including T=19](#class-iii-skew-steps)
&middot; [Missing T=23](#why-t23-is-impossible) &middot; [Lookup through T=100](#ideal-lattices-through-t100)
&middot; [Animated capsid tours](animations/CAPSIDS.md)

## Read the lattice

On a flat triangular grid, mark a point for one fivefold vertex. Walk `h` whole
steps along a grid direction and `k` whole steps along a direction 60 degrees away.
The endpoint marks the next fivefold vertex. The squared distance between the
vertices, in grid units, is `T = h^2 + hk + k^2`. Two steps each way give
`T = 4 + 4 + 4 = 12`. T is also the ratio of the area of one large icosahedron face
to that of one small grid triangle. In the ideal shell, the twenty large faces give
`20T` small triangles. [Caspar and Klug's construction](https://doi.org/10.1101/sqb.1962.027.001.005),
[VIPERdb lattice templates](https://viperdb.org/Icosahedral_Server.php)

![Four lattices showing a step walk, a geodesic mesh and a fivefold-centered polygon pattern. T=9 follows a grid line. T=12 uses equal offsets. The T=19 lattices show opposite skew.](figures/capsid_lattices.svg)

*Each pentagon in the Goldberg dual corresponds to a fivefold vertex in the geodesic
triangular mesh. Of the T=19 pair, the left drawing `(3, 2)` models the left-handed
lattice of phage N3. The right drawing `(2, 3)` shows its ideal mirror. The lookup
lists the pair once as `(3, 2)`, with the larger step first.*
[N3 handedness, Fig. 3 and Table 2](https://doi.org/10.1128/mBio.01579-17)

In the classic Caspar&ndash;Klug model, each of the twelve pentavalent sites holds
five subunits and each of the `10(T - 1)` hexavalent sites holds six. The total
`60T` consists of 60 symmetry-related copies of an asymmetric unit with `T` coat
positions. In the Goldberg dual each of the `20T` vertices meets three faces, each
contributing one of those coat positions. Copies of the same protein can occupy
these positions in slightly different local environments. This is
*quasi-equivalence*. [Principles of icosahedral virus structure](https://pmc.ncbi.nlm.nih.gov/articles/PMC3767311/)

Actual capsomers, the visible clusters of coat protein, can group the subunits in
other ways. At a hexavalent site with six neighbors, a double-jelly-roll trimer
contributes six domains in three chains. This atlas uses *pseudo-T* when a coat
follows the classic lattice geometry with different site occupancies or protein
identities. For example, a pseudo-T=3 shell can place three distinct proteins at
the positions that three copies of one protein fill in a classic T=3 shell.
[Double-jelly-roll capsid arrangements](https://pmc.ncbi.nlm.nih.gov/articles/PMC9719478/),
[Rhinovirus capsid study](https://pubmed.ncbi.nlm.nih.gov/2156077/)

### Trace the lattice walks

[![Nine capsid coats viewed along twofold axes, with paths of h and k steps between neighboring fivefold vertices. The paths are straight for Class I, have equal legs for Class II, and have unequal legs for Class III.](figures/capsid_walks.webp)](figures/capsid_walks.webp)

Start at the left pentagon, a fivefold vertex. Follow the teal `h` steps, then the
rust `k` steps. Count one step between adjacent markers. Rings mark
the intermediate sites and a pentagon marks the end. Class I follows a single row.
Class II can turn either way on the same achiral lattice. For Class III, the turn
after the longer leg shows the lattice hand as seen from outside.

The markers come from the deposited coordinates. Rice dwarf virus markers show
junctions among five or six P8 trimers. For the three pseudo-T coats, interior
markers show trimer centers. STIV's endpoints mark the penton bases beneath the
turrets. [Figure source and method](figures/capsid_plates/README.md#nine-lattice-walks)

## Find a virus structure

Start with VIPERdb's T-number index for capsid coordinates. Choose `pT21` for examples
such as bacteriophage PM2 (2W0C). In December 2026, the index had no T=12 category.
Its only T=19 listing was `19d`, with one entry, the bacterial carboxysome shell 8YVC.
[VIPERdb T-number index](https://viperdb.org/TNumber_Index.php),
[VIPERdb PM2 coordinate entry](https://viperdb.org/Info_Page.php?VDB=2w0c),
[VIPERdb T=19d listing](https://viperdb.org/services/tnumber_index.php?serviceName=tnumber_members&tnumber=19d),
[PDB 8YVC](https://www.rcsb.org/structure/8YVC)

Each pair lists the larger step first for comparison. The Class III examples identify
hand where established in the cited sources. **Hex sites** gives the ideal hexavalent
site count. PDB records give atomic coordinates and EMDB records give density maps.
An icosahedrally averaged reconstruction can hide a unique portal or another asymmetric
feature. Select a thumbnail to watch that modeled coat rotate. The animated gallery
shows [all nine tours in sync](animations/CAPSIDS.md#watch-all-nine-in-sync).
See the [capsid teaching notes](../examples/showcase/CAPSIDS.md) for coat selections and
[build the local comparison](USAGE.md#compare-the-nine-capsids) for lattice filters and
symmetry stops.

### Class I straight steps

One step count is zero. The edge follows a grid direction and the ideal lattice is achiral.

| T | Steps | Hex sites | Virus or layer | Archive and features |
| ---: | --- | ---: | --- | --- |
| 1 | (1, 0) | 0 | Satellite tobacco mosaic virus<br><a href="animations/capsids/T01_STMV_1A34_demo.webp"><img width="94" src="animations/capsids/T01_STMV_1A34_poster.webp" alt="Watch satellite tobacco mosaic virus rotate"></a> | Twelve pentamers make the 60-chain coat. [PDB 1A34](https://www.rcsb.org/structure/1A34), [STMV structure](https://www.nature.com/articles/361179a0) |
| 4 | (2, 0) | 30 | *Nudaurelia capensis* omega virus<br><a href="animations/capsids/T04_Nudaurelia_omega_1OHF_demo.webp"><img width="94" src="animations/capsids/T04_Nudaurelia_omega_1OHF_poster.webp" alt="Watch the Nudaurelia omega virus coat rotate"></a> | Each of the 240 coat positions derives from a precursor cleaved into a main beta chain and an internal gamma peptide. [PDB 1OHF](https://www.rcsb.org/structure/1OHF), [mature particle study](https://doi.org/10.1016/j.virol.2003.08.045) |
| 9 | (3, 0) | 80 | Mycobacteriophage Douge<br><a href="animations/capsids/T09_Douge_8ZDI_demo.webp"><img width="94" src="animations/capsids/T09_Douge_8ZDI_poster.webp" alt="Watch the Douge head rotate"></a> | The symmetric genome-free model has 540 gp8 positions. The intact virion has 535 gp8 subunits and a portal replacing one penton. [PDB 8ZDI](https://www.rcsb.org/structure/8ZDI), [EMD-39978](https://www.ebi.ac.uk/emdb/EMD-39978), [Douge structure](https://doi.org/10.1016/j.celrep.2025.116057) |
| 16 | (4, 0) | 150 | Herpes simplex virus 1 (HSV-1) | VP5 makes the pentons and hexons. The symmetric reconstruction shows the repeated shell, and a separate reconstruction resolves the unique portal. [PDB 6CGR](https://www.rcsb.org/structure/6CGR), [EMD-7472](https://www.ebi.ac.uk/emdb/EMD-7472), [portal study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6028144/) |
| 25 | (5, 0) | 240 | Bacteriophage PAU | An empty-head reconstruction shows the regular penton-and-hexon lattice. [EMD-8488](https://www.ebi.ac.uk/emdb/EMD-8488), [Hua et al., Figs. 2 and 3](https://doi.org/10.1128/mBio.01579-17) |
| 25 | (5, 0) | 240 | Human adenovirus 5 | On the same lattice as PAU, the hexons are double-jelly-roll trimers and the penton base is a different protein. The coat is pseudo-T=25. [PDB 6B1T](https://www.rcsb.org/structure/6B1T), [EMD-7034](https://www.ebi.ac.uk/emdb/EMD-7034), [adenovirus capsid study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3412078/) |
| 49 | (7, 0) | 480 | Salisaeta icosahedral phage 1 (SSIP-1) | The map gives a straight pseudo-T=49 lattice. The same T also permits the distinct skew pair (5, 3). [EMD-2061](https://www.ebi.ac.uk/emdb/EMD-2061), [SSIP-1 study, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3344969/) |

### Class II equal steps

The two nonzero step counts are equal. The edge bisects the two grid directions at
30 degrees and the ideal lattice is achiral.

| T | Steps | Hex sites | Virus or layer | Archive and features |
| ---: | --- | ---: | --- | --- |
| 3 | (1, 1) | 20 | Cowpea chlorotic mottle virus (CCMV)<br><a href="animations/capsids/T03_CCMV_1CWP_demo.webp"><img width="94" src="animations/capsids/T03_CCMV_1CWP_poster.webp" alt="Watch cowpea chlorotic mottle virus rotate"></a> | The native coat has 180 copies of one protein in three quasi-equivalent positions. [PDB 1CWP](https://www.rcsb.org/structure/1CWP), [native and swollen CCMV](https://doi.org/10.1016/S0969-2126(01)00135-6) |
| 3 | (1, 1) | 20 | Human rhinovirus 14 | The pseudo-T=3 shell has the same 180 exterior positions as CCMV, filled by 60 copies each of VP1, VP2 and VP3. VP4 lies inside the shell. [PDB 4RHV](https://www.rcsb.org/structure/4RHV), [rhinovirus structure](https://pubmed.ncbi.nlm.nih.gov/2156077/) |
| 12 | (2, 2) | 110 | Vibrio phage SIO-2 | Most procapsid hexons skew into pairs of trimers within the achiral lattice. Hexons centered on threefold axes appear nearly sixfold symmetric in the 15 &Aring; procapsid map. The mature head carries extra decoration proteins. [Procapsid EMD-5383](https://www.ebi.ac.uk/emdb/EMD-5383), [mature head EMD-5382](https://www.ebi.ac.uk/emdb/EMD-5382), [SIO-2 study, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC3302160/), [procapsid comparison, Fig. 4c](https://pmc.ncbi.nlm.nih.gov/articles/PMC11965321/#Fig4) |
| 27 | (3, 3) | 260 | Bacteriophage &Phi;KZ | The whole-head map shows the repeated lattice. A composite of locally refined maps resolves finer capsid detail. [PDB 8Y6V](https://www.rcsb.org/structure/8Y6V), [whole head EMD-38845](https://www.ebi.ac.uk/emdb/EMD-38845), [composite EMD-39002](https://www.ebi.ac.uk/emdb/EMD-39002), [PhiKZ study](https://doi.org/10.1038/s41467-024-50811-1) |
| 27 | (3, 3) | 260 | Sputnik virophage<br><a href="animations/capsids/pT27_Sputnik_3J26_demo.webp"><img width="94" src="animations/capsids/pT27_Sputnik_3J26_poster.webp" alt="Watch the Sputnik virophage coat rotate"></a> | On the same lattice as &Phi;KZ, 260 double-jelly-roll trimers occupy hexavalent sites and a separate protein forms the twelve pentamers. The coat is pseudo-T=27. [PDB 3J26](https://www.rcsb.org/structure/3J26), [EMD-5495](https://www.ebi.ac.uk/emdb/EMD-5495), [Sputnik structure](https://doi.org/10.1073/pnas.1211702109) |
| 147 | (7, 7) | 1,460 | Chilo iridescent virus (CIV) | A giant pseudo-T=147 lattice with trimeric capsomers and twelve vertex complexes. The capsomer patches can have a handed orientation even on the achiral lattice. [EMD-1580](https://www.ebi.ac.uk/emdb/EMD-1580), [CIV reconstruction](https://doi.org/10.1016/j.jmb.2008.11.002), [patch geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC3834589/) |

**Envelope comparison.** In Dabie bandavirus (SFTSV), T=12 describes the glycoprotein array
on the viral membrane, and the coordinate deposit covers a single asymmetric unit.
[SFTSV study, Fig. 2](https://www.nature.com/articles/s41467-023-41804-7#Fig2),
[PDB 8I4T](https://www.rcsb.org/structure/8I4T)

### Class III skew steps

The two nonzero step counts are unequal. Interchanging the two steps in the same
oriented grid produces the mirror lattice with the same T. Viewed from outside the
capsid, walk the longer leg first. The 60-degree turn toward the next fivefold
vertex is left for *laevo* and right for *dextro*.
[VIPERdb mirror templates](https://viperdb.org/Icosahedral_Server.php),
[T-number walkthrough](https://www.mdpi.com/2073-8994/12/4/556)

[![Exterior capsid views with numbered arrows between fivefold vertices. After two steps along a row, HK97 turns left and SV40 turns right.](figures/capsid_handedness.webp)](figures/capsid_handedness.webp)

*The two exterior views are scaled separately to a similar display size. The mirror
relationship describes the layout of capsomer sites. HK97 Head II has 420 gp5 chains
in pentamers and hexamers. SV40 has 360 VP1 chains in pentamers, with different
contacts between neighboring capsomers.*
[HK97 Head II, PDB 1OHG](https://www.rcsb.org/structure/1OHG),
[SV40 coat, PDB 1SVA](https://www.rcsb.org/structure/1SVA),
[T=7 handedness comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC1783380/).
[Figure source and method](figures/capsid_plates/README.md#two-lattice-hands)

| T | Steps | Hex sites | Virus or layer | Archive and features |
| ---: | --- | ---: | --- | --- |
| 7 | (2, 1) | 60 | Bacteriophage HK97<br><a href="animations/capsids/T07_HK97_1OHG_demo.webp"><img width="94" src="animations/capsids/T07_HK97_1OHG_poster.webp" alt="Watch the HK97 head rotate"></a> | The laevo Head II preparation has 420 coat subunits. In the intact phage a portal takes one penton site. [PDB 1OHG](https://www.rcsb.org/structure/1OHG), [Head II study](https://doi.org/10.1016/j.jmb.2003.09.035), [HK97 lattice and portal](https://pmc.ncbi.nlm.nih.gov/articles/PMC2586091/) |
| 7 | (2, 1) | 60 | Simian virus 40 (SV40) | The pseudo-T=7d lattice has the opposite hand from HK97. All 72 sites hold VP1 pentamers, including the 60 sites with six neighbors. This gives 360 VP1 chains. [PDB 1SVA](https://www.rcsb.org/structure/1SVA), [SV40 cryo-EM study](https://pubmed.ncbi.nlm.nih.gov/2540847/), [polyomavirus lattice](https://pmc.ncbi.nlm.nih.gov/articles/PMC7567489/) |
| 13 | (3, 1) | 120 | Rice dwarf virus outer P8 layer<br><a href="animations/capsids/T13_Rice_dwarf_1UF2_demo.webp"><img width="94" src="animations/capsids/T13_Rice_dwarf_1UF2_poster.webp" alt="Watch the rice dwarf virus P8 coat rotate"></a> | The laevo outer layer organizes 780 P8 chains into 260 trimers. The inner P3 core follows a separate lattice. [PDB 1UF2](https://www.rcsb.org/structure/1UF2), [outer shell trimer organization](https://journals.asm.org/doi/10.1128/jvi.72.11.8541-8549.1998) |
| 19 | (3, 2) | 180 | Bacteriophage N3 | The 9 &Aring; head map shows the skew arrangement. The study assigns laevo by model fitting. [EMD-8487](https://www.ebi.ac.uk/emdb/EMD-8487), [N3 lattice, Fig. 3 and Table 2](https://doi.org/10.1128/mBio.01579-17) |
| 19 | (3, 2) | 180 | Sinorhizobium phage &Phi;M12 | Full and empty head maps show a second laevo example. Tomography established the hand. [Full head EMD-5717](https://www.ebi.ac.uk/emdb/EMD-5717), [empty head EMD-5718](https://www.ebi.ac.uk/emdb/EMD-5718), [PhiM12 study](https://www.sciencedirect.com/science/article/pii/S0042682213006399) |
| 21 | (4, 1) | 200 | Bacteriophage PM2<br><a href="animations/capsids/pT21_PM2_2W0C_demo.webp"><img width="94" src="animations/capsids/pT21_PM2_2W0C_poster.webp" alt="Watch the PM2 coat rotate"></a> | The dextro pseudo-T=21 outer coat has 200 P2 double-jelly-roll trimers and twelve P1 pentamers, totaling 660 chains. [PDB 2W0C](https://www.rcsb.org/structure/2W0C), [PM2 X-ray model](https://doi.org/10.1016/j.molcel.2008.06.026), [ICTV morphology](https://ictv.global/report/chapter/corticoviridae/corticoviridae) |
| 28 | (4, 2) | 270 | Bacteriophages 121Q and YerA41-B | The two phages show opposite hands with the same T. 121Q is dextro. The 5.62 &Aring; map of the larger YerA41-B head shows a laevo lattice. [121Q EMD-8485](https://www.ebi.ac.uk/emdb/EMD-8485), [YerA41-B EMD-12590](https://www.ebi.ac.uk/emdb/EMD-12590), [handedness comparison, Fig. 1B](https://doi.org/10.1093/nar/gkac203) |
| 28 | (4, 2) | 270 | *Haloarcula hispanica* virus SH1 | On a dextro pseudo-T=28 lattice, two distinct single-jelly-roll major coat proteins form heterohexamers. [PDB 6QT9](https://www.rcsb.org/structure/6QT9), [EMD-4633](https://www.ebi.ac.uk/emdb/EMD-4633), [SH1 handedness](https://pmc.ncbi.nlm.nih.gov/articles/PMC2430350/) |
| 31 | (5, 1) | 300 | Sulfolobus turreted icosahedral virus 1 (STIV)<br><a href="animations/capsids/pT31_STIV_3J31_demo.webp"><img width="94" src="animations/capsids/pT31_STIV_3J31_poster.webp" alt="Watch the STIV coat rotate"></a> | The dextro pseudo-T=31 capsid has five double-jelly-roll trimers per asymmetric unit and prominent vertex turrets. [PDB 3J31](https://www.rcsb.org/structure/3J31), [EMD-5584](https://www.ebi.ac.uk/emdb/EMD-5584), [STIV architecture study](https://journals.asm.org/doi/10.1128/jvi.00708-10) |
| 43 | (6, 1) | 420 | Sulfolobus polyhedral virus 1 (SPV1) | The study calls the arrangement T=43. The 420 VP4 hexamers and twelve VP10 pentamers use different proteins. [PDB 6OJ0](https://www.rcsb.org/structure/6OJ0), [EMD-20083](https://www.ebi.ac.uk/emdb/EMD-20083), [SPV1 structure](https://doi.org/10.1073/pnas.1908242116) |
| 52 | (6, 2) | 510 | Lysinibacillus phage G | The dextro head has HK97-fold gp27 capsomers and gp26 decoration trimers. The paper gives the steps as (2, 6) in its orientation convention. [PDB 6WKK](https://www.rcsb.org/structure/6WKK), [EMD-21695](https://www.ebi.ac.uk/emdb/EMD-21695), [phage G study, Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7316594/) |

### Giant class III capsids

These rows give the pseudo-T of the outer capsomer lattice. Pentasymmetrons and
trisymmetrons are patches that span multiple capsomer sites.
[Giant virus capsid organization](https://pmc.ncbi.nlm.nih.gov/articles/PMC8328511/)

| Pseudo-T | Steps | Hex sites | Virus | Archive and features |
| ---: | --- | ---: | --- | --- |
| 169 | (8, 7) | 1,680 | Paramecium bursaria chlorella virus 1 (PBCV-1) | The 6NCL model and EMD-0436 show the repeating units of the dextro capsid. The C5-averaged map and its fitted model preserve the one specialized vertex. [PDB 6NCL](https://www.rcsb.org/structure/6NCL), [EMD-0436](https://www.ebi.ac.uk/emdb/EMD-0436), [EMD-34438](https://www.ebi.ac.uk/emdb/EMD-34438), [PDB 8H2I](https://www.rcsb.org/structure/8H2I), [PBCV-1 lattice, Fig. 1e](https://pmc.ncbi.nlm.nih.gov/articles/PMC4167659/) |
| 219 | (10, 7) | 2,180 | Phaeocystis pouchetii virus (PpV01) | Published reconstruction views show 2,192 total capsomer sites. The authors chose a hand for display and left the biological hand unresolved. [PpV01 study, Fig. 2](https://doi.org/10.1128/JVI.79.14.9236-9243.2005) |
| 247 | (11, 7) | 2,460 | Singapore grouper iridovirus (SGIV) | Compare the whole-virion map with the composite map and coordinates of one asymmetric unit. A different skew pair (14, 3) also gives 247. [PDB 8HIF](https://www.rcsb.org/structure/8HIF), [whole particle EMD-34251](https://www.ebi.ac.uk/emdb/EMD-34251), [composite EMD-34815](https://www.ebi.ac.uk/emdb/EMD-34815), [SGIV lattice, Fig. 1](https://doi.org/10.1038/s41467-023-37681-9) |
| 277 | (12, 7) | 2,760 | Faustovirus | The whole-particle map shows the outer lattice. The coordinate deposit is a crystal-based fitted model of the major capsid protein. [PDB 5J7V](https://www.rcsb.org/structure/5J7V), [outer shell EMD-8144](https://www.ebi.ac.uk/emdb/EMD-8144), [inner shell EMD-8145](https://www.ebi.ac.uk/emdb/EMD-8145), [Faustovirus study](https://doi.org/10.1073/pnas.1523999113) |
| 277 | (12, 7) | 2,760 | Medusavirus | The same lattice as Faustovirus carries numerous surface spikes. The maps cover genome-full and genome-empty particles. [Full EMD-32073](https://www.ebi.ac.uk/emdb/EMD-32073), [empty EMD-32072](https://www.ebi.ac.uk/emdb/EMD-32072), [Medusavirus structure](https://doi.org/10.1128/JVI.02130-18), [full and empty particles](https://doi.org/10.1128/jvi.01853-21) |
| 309 | (13, 7) | 3,080 | Jyvaskylavirus | The whole-capsid map shows a shell about 252 nm from vertex to vertex. BioStudies supplies predicted components fitted to the map. [EMD-51613](https://www.ebi.ac.uk/emdb/EMD-51613), [BioStudies S-BSST1654](https://www.ebi.ac.uk/biostudies/studies/S-BSST1654), [Jyvaskylavirus study, Fig. 5](https://elifesciences.org/articles/103492) |
| 499 | (18, 7) | 4,980 | Cafeteria roenbergensis virus (CroV) | The 21 &Aring; map resolves the capsomer array of an approximately 300 nm virion. [EMD-8748](https://www.ebi.ac.uk/emdb/EMD-8748), [CroV lattice walk, Fig. 2](https://doi.org/10.1038/s41598-017-05824-w) |

## Why T=23 is impossible

Rewrite the formula as `T = (h - k)^2 + 3hk`. An integer square leaves a remainder of
0 or 1 on division by 3. So does T, since `3hk` is a multiple of 3. The number 23
leaves remainder 2 and has no Caspar&ndash;Klug lattice. The nearest allowed values
are 21 with steps (4, 1) and 25 with steps (5, 0).

The `T23` in bacteriophage &Phi;CjT23 is part of its name. Its capsid follows the
same dextro pseudo-T=21 lattice as PM2, with steps (4, 1).
[&Phi;CjT23 structure study](https://www.nature.com/articles/s41467-022-35123-6),
[PDB 7ZZZ](https://www.rcsb.org/structure/7ZZZ)

The same rule excludes 2 from the classical lattice. VIPERdb's **T=2** category
uses a different convention. For example, yeast L-A virus has 60 asymmetric dimers,
so its capsid contains 120 coat chains, two per icosahedral asymmetric unit.
[VIPERdb T=2 listing](https://viperdb.org/services/tnumber_index.php?serviceName=tnumber_members&tnumber=2),
[ViralZone T=2 convention](https://viralzone.expasy.org/838.html), [L-A virus PDB 1M1C](https://www.rcsb.org/structure/1M1C)

## Ideal lattices through T=100

The geodesic triangulation has `F = 20T` triangles. Each of the three sides of a
triangle is shared with a neighbor, so `E = 30T`. Euler's relation
`V - E + F = 2` gives `V = 10T + 2`. Twelve vertices have degree five. The other
`10(T - 1)` vertices have degree six. In the Goldberg dual, each of those vertices
becomes a polygon. The two polyhedra have the same edge count and exchange vertices
and faces. The broader polyhedron catalog inspired this atlas.
[Geodesic and Goldberg polyhedra list](https://en.wikipedia.org/wiki/List_of_geodesic_polyhedra_and_Goldberg_polyhedra)

Each row is one nonnegative step pair with `h >= k` and `1 <= T <= 100`. Swap the
steps for the Class III mirror. T=49 permits a Class I and a Class III lattice.
T=91 permits two Class III pairs, each with its own mirror. The counts in this
table describe ideal geometry. `60T` is the count of subunit positions in the
classic pentamer-and-hexamer model.

| T | Steps | Class | Vertices / dual faces | Shared edges | Triangles / dual vertices | Hex sites | Ideal coat positions |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | (1, 0) | I | 12 | 30 | 20 | 0 | 60 |
| 3 | (1, 1) | II | 32 | 90 | 60 | 20 | 180 |
| 4 | (2, 0) | I | 42 | 120 | 80 | 30 | 240 |
| 7 | (2, 1) | III | 72 | 210 | 140 | 60 | 420 |
| 9 | (3, 0) | I | 92 | 270 | 180 | 80 | 540 |
| 12 | (2, 2) | II | 122 | 360 | 240 | 110 | 720 |
| 13 | (3, 1) | III | 132 | 390 | 260 | 120 | 780 |
| 16 | (4, 0) | I | 162 | 480 | 320 | 150 | 960 |
| 19 | (3, 2) | III | 192 | 570 | 380 | 180 | 1,140 |
| 21 | (4, 1) | III | 212 | 630 | 420 | 200 | 1,260 |
| 25 | (5, 0) | I | 252 | 750 | 500 | 240 | 1,500 |
| 27 | (3, 3) | II | 272 | 810 | 540 | 260 | 1,620 |
| 28 | (4, 2) | III | 282 | 840 | 560 | 270 | 1,680 |
| 31 | (5, 1) | III | 312 | 930 | 620 | 300 | 1,860 |
| 36 | (6, 0) | I | 362 | 1,080 | 720 | 350 | 2,160 |
| 37 | (4, 3) | III | 372 | 1,110 | 740 | 360 | 2,220 |
| 39 | (5, 2) | III | 392 | 1,170 | 780 | 380 | 2,340 |
| 43 | (6, 1) | III | 432 | 1,290 | 860 | 420 | 2,580 |
| 48 | (4, 4) | II | 482 | 1,440 | 960 | 470 | 2,880 |
| 49 | (5, 3) | III | 492 | 1,470 | 980 | 480 | 2,940 |
| 49 | (7, 0) | I | 492 | 1,470 | 980 | 480 | 2,940 |
| 52 | (6, 2) | III | 522 | 1,560 | 1,040 | 510 | 3,120 |
| 57 | (7, 1) | III | 572 | 1,710 | 1,140 | 560 | 3,420 |
| 61 | (5, 4) | III | 612 | 1,830 | 1,220 | 600 | 3,660 |
| 63 | (6, 3) | III | 632 | 1,890 | 1,260 | 620 | 3,780 |
| 64 | (8, 0) | I | 642 | 1,920 | 1,280 | 630 | 3,840 |
| 67 | (7, 2) | III | 672 | 2,010 | 1,340 | 660 | 4,020 |
| 73 | (8, 1) | III | 732 | 2,190 | 1,460 | 720 | 4,380 |
| 75 | (5, 5) | II | 752 | 2,250 | 1,500 | 740 | 4,500 |
| 76 | (6, 4) | III | 762 | 2,280 | 1,520 | 750 | 4,560 |
| 79 | (7, 3) | III | 792 | 2,370 | 1,580 | 780 | 4,740 |
| 81 | (9, 0) | I | 812 | 2,430 | 1,620 | 800 | 4,860 |
| 84 | (8, 2) | III | 842 | 2,520 | 1,680 | 830 | 5,040 |
| 91 | (6, 5) | III | 912 | 2,730 | 1,820 | 900 | 5,460 |
| 91 | (9, 1) | III | 912 | 2,730 | 1,820 | 900 | 5,460 |
| 93 | (7, 4) | III | 932 | 2,790 | 1,860 | 920 | 5,580 |
| 97 | (8, 3) | III | 972 | 2,910 | 1,940 | 960 | 5,820 |
| 100 | (10, 0) | I | 1,002 | 3,000 | 2,000 | 990 | 6,000 |
