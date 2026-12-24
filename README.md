# protein-structure-animator

Biology instructors can turn published molecular structures into looping animations for slides.
Watch a replication fork open, trace the base pairs in DNA or look inside a turning molecular motor.

The classroom gallery has 21 individual movies.
**[Compare nine icosahedral virus capsids](#icosahedral-virus-capsids)** from the simple shell
of satellite tobacco mosaic virus to the turreted coat of STIV.

The seven-part replication story follows [origin opening](#opening-the-replication-origin),
[fork opening](#opening-a-dna-replication-fork),
[priming](#protecting-strands-and-making-primers),
[leading-strand synthesis](#loading-a-clamp-and-extending-the-leading-strand),
[Okazaki fragments](#making-okazaki-fragments), [maturation](#replacing-primers-and-sealing-nicks),
and [chromosome separation](#converging-forks-and-separating-chromosomes).
See the [112-second series timeline, teaching cues, named stills, and build command](examples/replication/README.md#watch-as-one-story).
For a separate [human Top1 comparison](#human-top1-comparison), watch a single backbone nick as the duplex relaxes.

Watch the [40-second protein close-ups](examples/replication/README.md#watch-the-proteins-move)
for five deposited pairs and three illustrative hinge actions.

## Opening the replication origin

How can a protein ring surround a DNA strand with no free end?

<a href="docs/animations/replication_origin_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_origin_poster.webp">
    <img src="docs/animations/replication_origin_demo.webp" width="896"
      alt="Green initiators open a bubble. A close-up shows a red loader opening a gold helicase ring around one strand.">
  </picture>
</a>

Watch DnaC hold the gold DnaB ring open while one teal template enters. DnaB then encircles
that template and remains loaded as DnaC releases. Follow the right-hand helicase into the next
clip.

[Teaching notes and rebuild](examples/replication_origin/README.md) |
[Origin builder](builders/build_replication_origin.py) |
[See helicase and its loader](docs/animations/replication_origin_poster.webp)

## Opening a DNA replication fork

How can helicase keep opening DNA when each turn adds strain ahead of the fork?

<a href="docs/animations/replication_fork_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_fork_poster.webp">
    <img src="docs/animations/replication_fork_demo.webp" width="896"
      alt="Wide major and narrow minor grooves alternate along DNA. Gold helicase separates DNA as purple DNA gyrase makes two staggered transient backbone cuts, holds the DNA ends, passes a second duplex through the gate, and reseals it to relieve extra twist ahead.">
  </picture>
</a>

Watch the strands separate behind gold helicase as turns crowd ahead. Find purple gyrase on the
duplex at 8 seconds, its two cuts at 10.1 seconds, an intact segment of the same DNA passing
through at 12.3 seconds, and both backbones rejoined by 15.1 seconds. Use the solid and dashed
turn widths as a relief cue.

[Build the animated SVG and slide video](examples/replication_fork/README.md) |
[See the builder](builders/build_replication_fork.py) |
[View both enzymes bound before the cuts](docs/animations/replication_fork_poster.webp) |
[Compare the human Top1 single-nick mechanism](#human-top1-comparison)

## Protecting strands and making primers

Why does exposed single-stranded DNA need help before DNA polymerase can begin?

<a href="docs/animations/replication_priming_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_priming_poster.webp">
    <img src="docs/animations/replication_priming_demo.webp" width="896"
      alt="Sequential views show green SSB holding a teal single-stranded template, then magenta primase building a short red RNA primer with a labeled free three-prime end.">
  </picture>
</a>

At 1.4 s SSB grips the exposed template, then releases the local view before DnaG arrives at
5.1 s. Watch the red RNA primer grow from 6.1 s and find its free 3&#8242; end at 9.1 s; that
visible end is where Pol III can begin DNA synthesis.

[Teaching guide](examples/replication/README.md#protecting-strands-and-making-primers) |
[See the builder](builders/build_replication_priming.py) |
[See the primed template](docs/animations/replication_priming_poster.webp)

## Loading a clamp and extending the leading strand

How does Pol III stay attached while it copies the leading strand?

<a href="docs/animations/replication_leading_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_leading_poster.webp">
    <img src="docs/animations/replication_leading_demo.webp" width="896"
      alt="An orange beta clamp closes around a primed DNA junction. Green DNA polymerase III docks at the primer three-prime end and moves right as the new leading strand grows.">
  </picture>
</a>

Watch the clamp loader close the &beta; clamp around the primed junction and release it on DNA.
Then find Pol III at the growing 3&#8242; end and follow new leading-strand DNA toward the fork.

[Teaching guide](examples/replication/README.md#loading-a-clamp-and-extending-the-leading-strand) |
[See the builder](builders/build_replication_leading.py) |
[See the loaded clamp](docs/animations/replication_leading_poster.webp)

## Making Okazaki fragments

Why does the lagging strand need repeated primers when the fork moves only one way?

<a href="docs/animations/replication_lagging_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_lagging_poster.webp">
    <img src="docs/animations/replication_lagging_demo.webp" width="896"
      alt="A gold helicase advances rightward at a fork. Magenta primase and green DNA polymerase III make two separate purple DNA fragments leftward from red RNA primers.">
  </picture>
</a>

Each newly exposed stretch gets a primer. Watch Pol III release the first fragment at 5.2 s,
then engage the next primer at 7.7 s and release it at 10.9 s. The 11.8-s caption cues the
remaining nick, which is visible once Pol III has released at 11.9 s and carries into the next
chapter.

[Teaching guide](examples/replication/README.md#making-okazaki-fragments) |
[See the builder](builders/build_replication_lagging.py) |
[See the second fragment growing](docs/animations/replication_lagging_poster.webp)

## Replacing primers and sealing nicks

What must happen after an RNA primer has done its job?

<a href="docs/animations/replication_maturation_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_maturation_poster.webp">
    <img src="docs/animations/replication_maturation_demo.webp" width="896"
      alt="Amber DNA polymerase I replaces a red RNA primer with purple DNA. Raspberry ligase binds a remaining nick between a labeled three-prime hydroxyl and five-prime phosphate, then seals the bond.">
  </picture>
</a>

Pol I replaces the primer with DNA. Its highlighted moving loop appears only during the local
replacement view; it is a cue to find Pol I, not a measured movement. At 7.5 s one nick remains;
ligase clasps the nick's 3&#8242; OH and 5&#8242; phosphate at 9.6 s and seals it at 10.7 s.

[Teaching guide](examples/replication/README.md#replacing-primers-and-sealing-nicks) |
[See the builder](builders/build_replication_maturation.py) |
[See ligase at the nick](docs/animations/replication_maturation_poster.webp)

## Converging forks and separating chromosomes

Why can copied circular chromosomes remain linked after both forks finish?

<a href="docs/animations/replication_termination_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_termination_poster.webp">
    <img src="docs/animations/replication_termination_demo.webp" width="896"
      alt="Two linked circular daughter chromosomes meet at a crossing. Purple topoisomerase IV opens a local gate, passes one intact duplex through it, reseals the gate, and leaves two separate circles.">
  </picture>
</a>

Topo IV acts at one DNA crossing. Pause at 9 s to see an intact duplex pass through its local
gate, then at 10.8 s to see both backbones resealed. The changed crossing lets the daughter
chromosomes separate.

[Teaching guide](examples/replication/README.md#converging-forks-and-separating-chromosomes) |
[See the builder](builders/build_replication_termination.py) |
[See duplex passage through Topo IV](docs/animations/replication_termination_poster.webp)

## Human Top1 comparison

Which DNA backbone stays intact while Top1 relaxes the paired duplex?

<a href="docs/animations/replication_top1_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/replication_top1_poster.webp">
    <img src="docs/animations/replication_top1_demo.webp" width="896"
      alt="Human Top1 makes a single nick in the teal backbone. The free end swivels around the intact blue strand. Top1 then reseals the nick.">
  </picture>
</a>

Human type IB topoisomerase I (Top1) nicks the teal backbone and holds its 3&#8242; phosphate. The
free 5&#8242; end swivels around the continuous blue strand. All bases stay paired. Top1 seals the nick
after the DNA relaxes. Bacterial gyrase makes two staggered cuts, one in each backbone.

The captions mark the nick, controlled swivel, one-turn relaxation, resealing, and release.
They are approximate teaching beats rather than exact onsets and do not measure reaction kinetics.

[Top1 builder](builders/build_replication_top1.py) |
[Type IB teaching notes](examples/replication/TYPE_IB.md) |
[See Top1 at the nick](docs/animations/replication_top1_poster.webp)

The loop captions mark approximate teaching beats rather than exact onsets. The
[replication guide](examples/replication/README.md#evidence-and-limits) separates deposited
endpoint comparisons from authored gate and cap motions.

## Icosahedral virus capsids

Each tour turns the camera around a fixed Protein Data Bank coat model. Keep your eyes at the
center of the shell. Start at a fivefold vertex, where a pattern repeats five times around the
center. Find two repeats at the edge midpoint and three at the face center. The camera returns
to the starting vertex.

In the first six tours, the triangulation number *T* counts coat positions in one of the
60 symmetry-related groups. Each color marks the corresponding position across those groups.
In the final three tours, *pseudo-T* describes the lattice. Three protein chains with two
jelly-roll domains each fill a six-neighbor site. Each color marks a set of equivalent trimers
or a feature at the fivefold vertices. Each panel uses its own scale.

Count the *h* and *k* steps between neighboring fivefold vertices on all nine shells.
Class I follows one grid direction, Class II takes equal steps in two directions, and
Class III takes unequal, nonzero steps. [Trace the lattice walks](docs/VIRUS_CAPSIDS.md#trace-the-lattice-walks)

Follow two steps along a row in HK97 (*T* = 7) and SV40 (*pseudo-T* = 7). On the third
step, HK97 turns left (*laevo*) and SV40 turns right (*dextro*).
[See both hands](docs/figures/capsid_handedness.webp)
Find more experimental structures and ideal lattices in the virus capsid atlas.
[docs/VIRUS_CAPSIDS.md](docs/VIRUS_CAPSIDS.md)

<table>
  <tr>
    <th scope="col" width="270"><a href="builders/build_stmv.py">STMV</a><br>1A34<br><i>T</i> = 1 &middot; 60 positions</th>
    <th scope="col" width="270"><a href="builders/build_ccmv.py">CCMV</a><br>1CWP<br><i>T</i> = 3 &middot; 180 positions</th>
    <th scope="col" width="270"><a href="builders/build_nomega.py">Nudaurelia omega virus</a><br>1OHF<br><i>T</i> = 4 &middot; 240 positions</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/capsids/T01_STMV_1A34_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T01_STMV_1A34_poster.webp">
          <img src="docs/animations/capsids/T01_STMV_1A34_demo.webp" width="270"
            alt="Salmon-colored STMV coat has five copies around a small opening at the vertex">
        </picture>
      </a><br><a href="docs/animations/capsids/T01_STMV_1A34_poster.webp">STMV still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/T03_CCMV_1CWP_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T03_CCMV_1CWP_poster.webp">
          <img src="docs/animations/capsids/T03_CCMV_1CWP_demo.webp" width="270"
            alt="Five green coat copies meet at the CCMV vertex, bordered by blue and gold copies">
        </picture>
      </a><br><a href="docs/animations/capsids/T03_CCMV_1CWP_poster.webp">CCMV still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/T04_Nudaurelia_omega_1OHF_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T04_Nudaurelia_omega_1OHF_poster.webp">
          <img src="docs/animations/capsids/T04_Nudaurelia_omega_1OHF_demo.webp" width="270"
            alt="Five coral coat positions form a ring amid gold, violet and blue patches">
        </picture>
      </a><br><a href="docs/animations/capsids/T04_Nudaurelia_omega_1OHF_poster.webp">Nudaurelia still</a>
    </td>
  </tr>
</table>

<table>
  <tr>
    <th scope="col" width="270"><a href="builders/build_hk97.py">HK97 Head II</a><br>1OHG<br><i>T</i> = 7 &middot; 420 positions</th>
    <th scope="col" width="270"><a href="builders/build_douge.py">Phage Douge</a><br>8ZDI<br><i>T</i> = 9 &middot; 540 positions</th>
    <th scope="col" width="270"><a href="builders/build_rice_dwarf.py">Rice dwarf virus outer coat</a><br>1UF2<br><i>T</i> = 13 &middot; 780 positions</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/capsids/T07_HK97_1OHG_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T07_HK97_1OHG_poster.webp">
          <img src="docs/animations/capsids/T07_HK97_1OHG_demo.webp" width="270"
            alt="A pale blue five-part cluster marks each HK97 vertex among multicolored six-part clusters">
        </picture>
      </a><br><a href="docs/animations/capsids/T07_HK97_1OHG_poster.webp">HK97 still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/T09_Douge_8ZDI_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T09_Douge_8ZDI_poster.webp">
          <img src="docs/animations/capsids/T09_Douge_8ZDI_demo.webp" width="270"
            alt="Bright gold five-part clusters mark the Douge vertices on a mostly blue-green shell">
        </picture>
      </a><br><a href="docs/animations/capsids/T09_Douge_8ZDI_poster.webp">Douge still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/T13_Rice_dwarf_1UF2_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/T13_Rice_dwarf_1UF2_poster.webp">
          <img src="docs/animations/capsids/T13_Rice_dwarf_1UF2_demo.webp" width="270"
            alt="Five purple trimers surround a vertex on the rice dwarf virus outer coat">
        </picture>
      </a><br><a href="docs/animations/capsids/T13_Rice_dwarf_1UF2_poster.webp">Rice dwarf virus still</a>
    </td>
  </tr>
</table>

<table>
  <tr>
    <th scope="col" width="270"><a href="builders/build_pm2.py">Phage PM2</a><br>2W0C<br>
      pseudo-<i>T</i> = 21d &middot; (4, 1)<br>200 P2 trimers &middot; 12 P1 spikes</th>
    <th scope="col" width="270"><a href="builders/build_sputnik.py">Sputnik virophage</a><br>3J26<br>
      pseudo-<i>T</i> = 27 &middot; (3, 3)<br>260 trimers &middot; 12 pentons</th>
    <th scope="col" width="270"><a href="builders/build_stiv.py">Turreted virus STIV</a><br>3J31<br>
      pseudo-<i>T</i> = 31d &middot; (5, 1)<br>300 trimers &middot; 12 turrets</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/capsids/pT21_PM2_2W0C_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/pT21_PM2_2W0C_poster.webp">
          <img src="docs/animations/capsids/pT21_PM2_2W0C_demo.webp" width="270"
            alt="Gold spikes rise at the PM2 vertices above blue, mint and pink trimers">
        </picture>
      </a><br><a href="docs/animations/capsids/pT21_PM2_2W0C_poster.webp">PM2 still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/pT27_Sputnik_3J26_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/pT27_Sputnik_3J26_poster.webp">
          <img src="docs/animations/capsids/pT27_Sputnik_3J26_demo.webp" width="270"
            alt="Rose pentons mark the Sputnik vertices amid green, blue and yellow trimers">
        </picture>
      </a><br><a href="docs/animations/capsids/pT27_Sputnik_3J26_poster.webp">Sputnik still</a>
    </td>
    <td align="center">
      <a href="docs/animations/capsids/pT31_STIV_3J31_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/capsids/pT31_STIV_3J31_poster.webp">
          <img src="docs/animations/capsids/pT31_STIV_3J31_demo.webp" width="270"
            alt="Teal STIV turrets rise from mint bases above pink, gold and purple trimers">
        </picture>
      </a><br><a href="docs/animations/capsids/pT31_STIV_3J31_poster.webp">STIV still</a>
    </td>
  </tr>
</table>

[Watch all nine tours in sync](docs/animations/capsids/capsid_comparison_demo.webp) or
[view the static poster](docs/animations/capsids/capsid_comparison_poster.webp).
[Build the comparison](#build-the-classroom-gallery) or see the selections and teaching notes
in [examples/showcase/CAPSIDS.md](examples/showcase/CAPSIDS.md).

## Twelve structures in motion

Select a name to see its builder or a molecule to open its loop.
[Render trypsin](#quick-start) or [browse the stills](docs/figures/showcase_overview.webp).

### Follow DNA and RNA

Watch the nucleosome tip on edge. Then find the pink anticodon and the gold CCA end on tRNA.

<table>
  <tr>
    <th width="288"><a href="builders/build_dna.py">B-DNA</a><br>1BNA</th>
    <th width="288"><a href="builders/build_nucleosome.py">Nucleo&shy;some</a><br>1AOI</th>
    <th width="288"><a href="builders/build_trna.py">tRNA</a><br>1EHZ</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/dna_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/dna_poster.webp">
          <img src="docs/animations/dna_demo.webp" alt="A pink band traces base pairs along the DNA helix">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/nucleosome_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/nucleosome_poster.webp">
          <img src="docs/animations/nucleosome_demo.webp" alt="The nucleosome tips from a face-on view to show two arcs of orange and gold DNA in profile">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/trna_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/trna_poster.webp">
          <img src="docs/animations/trna_demo.webp" alt="Folded tRNA rocks between a broad L and a narrow profile with two colored tips">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Pink traces base pairs.</td>
    <td align="center">DNA wraps around eight histones.</td>
    <td align="center">Two sites lie at opposite tips.</td>
  </tr>
</table>

### Look inside a pocket

Pink marks bound benzamidine in trypsin. In lysozyme it marks part of the protein itself.
Watch the blue shell of myoglobin fade until you can see the face of the heme.

<table>
  <tr>
    <th width="288"><a href="builders/build_trypsin.py">Trypsin</a><br>3PTB</th>
    <th width="288"><a href="builders/build_lysozyme.py">Lyso&shy;zyme</a><br>1LYZ</th>
    <th width="288"><a href="builders/build_myoglobin.py">Myo&shy;globin</a><br>1MBN</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/trypsin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/trypsin_poster.webp">
          <img src="docs/animations/trypsin_demo.webp" alt="Blue trypsin rocks around pink benzamidine lodged in its pocket">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/lysozyme_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/lysozyme_poster.webp">
          <img src="docs/animations/lysozyme_demo.webp" alt="A tilted view of a teal cleft reveals pink Glu35 and gold Asp52">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/myoglobin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/myoglobin_poster.webp">
          <img src="docs/animations/myoglobin_demo.webp" alt="Blue globin fades to reveal the face of a burgundy heme and its gold iron atom">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">A bound ligand in pink</td>
    <td align="center">Glu35 in pink, Asp52 in gold</td>
    <td align="center">Heme iron in gold</td>
  </tr>
</table>

### Count the chains

Triose phosphate isomerase (TIM) fades one subunit at a time. In the triple helix, pink
marks hydroxyproline. As hemoglobin turns, look for the burgundy hemes.

<table>
  <tr>
    <th width="288"><a href="builders/build_isomerase.py">TIM dimer</a><br>1TIM</th>
    <th width="288"><a href="builders/build_collagen.py">Collagen model</a><br>1BKV</th>
    <th width="288"><a href="builders/build_hemoglobin.py">Hemo&shy;globin</a><br>2HHB</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/isomerase_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/isomerase_poster.webp">
          <img src="docs/animations/isomerase_demo.webp" alt="Teal and violet copies of triose phosphate isomerase fade in turn, exposing their interface">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/collagen_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/collagen_poster.webp">
          <img src="docs/animations/collagen_demo.webp" alt="Three chains wind around one axis as hydroxyprolines turn pink">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/hemoglobin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/hemoglobin_poster.webp">
          <img src="docs/animations/hemoglobin_demo.webp" alt="Four globin chains rotate to bring burgundy hemes into view">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Two copies of one chain</td>
    <td align="center">Three chains in a helix</td>
    <td align="center">Two alpha and two beta chains</td>
  </tr>
</table>

### Trace a single chain

Follow the teal highlight along ubiquitin. Look through the barrel of green fluorescent
protein (GFP). In crambin, count the disulfides when the sulfur pairs come into view.

<table>
  <tr>
    <th width="288"><a href="builders/build_ubiquitin.py">Ubiquitin</a><br>1UBQ</th>
    <th width="288"><a href="builders/build_gfp.py">GFP</a><br>1GFL</th>
    <th width="288"><a href="builders/build_crambin.py">Crambin</a><br>1CRN</th>
  </tr>
  <tr>
    <td align="center">
      <a href="docs/animations/ubiquitin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/ubiquitin_poster.webp">
          <img src="docs/animations/ubiquitin_demo.webp" alt="Teal color advances across folded ubiquitin toward a gold tail">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/gfp_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/gfp_poster.webp">
          <img src="docs/animations/gfp_demo.webp" alt="The green fluorescent protein barrel turns transparent around a gold segment with pink residues 65 to 67">
        </picture>
      </a>
    </td>
    <td align="center">
      <a href="docs/animations/crambin_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="docs/animations/crambin_poster.webp">
          <img src="docs/animations/crambin_demo.webp" alt="Three colored pairs of sulfur atoms turn inside a translucent violet protein">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center">Gold tail (71-76)</td>
    <td align="center">Residues 65-67 in pink</td>
    <td align="center">One color per sulfur pair</td>
  </tr>
</table>

All twelve structures keep their original coordinates. The camera, color and opacity change.
Each molecule has its own scale. The loops show neither chemical reactions nor measured kinetics.
[Teaching questions and PDB sources](examples/showcase/README.md#teaching-questions-and-selections)
give the selections behind each view.

## What actually moves?

Compare a staged motor, a change of viewpoint and a protein shape change. Each five-second
loop links to its recipe.

### ATP synthase motor

<a href="examples/atp_synthase_motor/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/animations/atp_synthase_motor_poster.webp">
    <img src="docs/animations/atp_synthase_motor.webp" width="360"
      alt="Rust Goodsell ATP synthase rotor turns inside a fixed stator cutaway across a membrane">
  </picture>
</a>

The rotor turns against a fixed stator. A cutaway exposes the shaft while the camera stays
still. The rotor can overlap the frozen head. This staged illustration does not predict the
rate of ATP production.

> "Turn the ATP synthase rotor inside a fixed stator, exposing the shaft through a cutaway."

[examples/atp_synthase_motor/README.md](examples/atp_synthase_motor/README.md) |
[Transparent WebP](docs/animations/atp_synthase_motor.webp) |
[Static poster](docs/animations/atp_synthase_motor_poster.webp).

### GroEL assembly

<a href="examples/groel_rotation/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/animations/groel_rotation_alpha_poster.webp">
    <img src="docs/animations/groel_rotation_alpha.webp" width="640"
      alt="Rust Goodsell view rotates the complete fourteen-subunit GroEL assembly">
  </picture>
</a>

The camera circles all fourteen GroEL subunits. The two rings stay fixed relative to each
other. This view shows the folding compartment without GroES or a folding cycle.

> "Rotate the complete GroEL assembly once, keeping its chain colors and a transparent background."

[examples/groel_rotation/README.md](examples/groel_rotation/README.md) |
[Transparent WebP](docs/animations/groel_rotation_alpha.webp) |
[Static poster](docs/animations/groel_rotation_alpha_poster.webp).

### Hexokinase closure

<a href="examples/hexokinase_closure/README.md">
  <picture>
    <source media="(prefers-reduced-motion: reduce)"
      srcset="docs/animations/hexokinase_closure_alpha_poster.webp">
    <img src="docs/animations/hexokinase_closure_alpha.webp" width="360"
      alt="Mol* transparent hexokinase surface closes and reopens around fixed magenta glucose">
  </picture>
</a>

The lobes close and reopen around magenta glucose. Mol* shows an interpolation between
two experimental protein structures with glucose held in a staged pose. The intermediate
shapes illustrate induced fit. The animation cannot establish a binding path or reaction rate.

> "Show hexokinase closing and reopening, with glucose visible through the surface."

[examples/hexokinase_closure/README.md](examples/hexokinase_closure/README.md) |
[Transparent WebP](docs/animations/hexokinase_closure_alpha.webp) |
[Static poster](docs/animations/hexokinase_closure_alpha_poster.webp).

All previews loop continuously and include static alternatives for browsers that request
reduced motion. The [capture record](docs/active_plans/reports/atp_synthase_gallery.md)
covers the framing and timing of these three examples.

### Appearance options

These **static 3N0G stills** compare representation choices for the same isoprene synthase example.
Choose spheres for atom detail or a smooth surface for overall shape.

<p>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/oxillustrate_preview.webp" width="240"
    alt="Rust oxillustrate: canonical Goodsell atom spheres"></a>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/molstar_spacefill.webp" width="240"
    alt="Mol*: illustrated atom spheres"></a>
  <a href="examples/appearance_3n0g/README.md"><img
    src="examples/appearance_3n0g/molstar_surface.webp" width="240"
    alt="Mol*: smooth molecular surface"></a>
</p>

From left to right, the views use Rust oxillustrate spheres, Mol\* spheres and a Mol\* smooth
surface. Compare the ligand and magnesium in the
[3N0G example](examples/appearance_3n0g/README.md).

## Quick start

Render one ten-second clip with [builders/build_trypsin.py](builders/build_trypsin.py).
You need a Git checkout of this project, Bash, Python 3 with pip, curl, FFmpeg and
a separate checkout of `goodsell-oxillustrate-rs`. Building the renderer requires Rust and Cargo.
See [docs/INSTALL.md](docs/INSTALL.md) for setup or to use an existing executable.

Run from the repository root in Bash. Set `renderer_dir` to the location of the Rust checkout.
The download script fetches missing entries from the
[gallery and replication input list](examples/showcase/inputs.txt). It preserves existing
mmCIF files and validates their entry IDs and coordinates. Render records include hashes of
the inputs passed to the renderer.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --manifest-path "$renderer_dir/Cargo.toml"
illustrate="$renderer_dir/target/release/illustrate"
source source_me.sh && python3 -m pip install -r pip_requirements.txt
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. Watch the pink ligand stay in the pocket as the
blue protein turns. The coordinates stay fixed throughout the 160 frames. MP4 and GIF
have white backgrounds. For a transparent loop in a browser, open `animation.webp`.
Use `poster.webp` for a transparent still.

## Build the classroom gallery

Each [gallery builder](builders/) chooses one molecule's atoms, colors and motion.
The shared library in [protein_animator/](protein_animator/) handles framing, rendering
and encoding. Install `rsvg-convert` for the capsid comparison labels. In the same Bash
session, build the 21 individual classroom movies and the local gallery.

```bash
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html` in a browser. Filter by topic, pause the group or enlarge
one molecule. Choose **Virus capsids** or open `output/showcase/index.html#capsids` to compare
the nine tours. Filter the capsids by Class I, II or III, jump to the fivefold, twofold or
threefold view, or play the tours together. Keep `output/quaternary/` beside `output/showcase/`
because the gallery loads two clips from it. The pair also has a separate comparison at
`output/quaternary/index.html`.

See [examples/showcase/README.md](examples/showcase/README.md) for classroom questions
and [examples/quaternary/README.md](examples/quaternary/README.md) for the two-structure
comparison.

To build just the capsid comparison, run this in the same Bash session after downloading
the inputs.

```bash
source source_me.sh && python3 -m examples.showcase.render_capsids --illustrate "$illustrate"
```

Open `output/showcase/capsids.html` to compare the nine tours. Both builds write
the synchronized 1080p movie to `output/showcase/capsids.mp4`. Find individual movies
in `output/showcase/capsids/`, for example `T07_HK97_1OHG.mp4`.

**Showing these in class?** Use one MP4 per slide in LibreOffice Impress. Put `capsids.mp4`
on a slide to show all nine capsids together in one movie. The original twelve clips played
one per slide on our Mac. With twelve movies on one slide, only the first moved. See the
[playback checks](examples/showcase/README.md#verification-on-2026-12-23) and
[media guide](docs/tools/MEDIA.md).

## Choose a workflow

| Goal | Guide |
| --- | --- |
| Run one builder, find its files or change the camera | [docs/USAGE.md](docs/USAGE.md) |
| Choose a renderer or prepare a trajectory | [docs/TOOLS.md](docs/TOOLS.md) |
| Check molecular interpretation, coordinates and playback | [docs/ANIMATION_GUIDANCE.md](docs/ANIMATION_GUIDANCE.md) |
| Follow a structure from input to encoded media | [docs/CODE_ARCHITECTURE.md](docs/CODE_ARCHITECTURE.md) |
| Find scripts, templates and generated files | [docs/FILE_STRUCTURE.md](docs/FILE_STRUCTURE.md) |

The native Rust renderer supplies Goodsell-style spheres. Mol* supplies smooth surfaces and
interactive views. The original examples have their own commands and scientific limits.

- [examples/groel_rotation/README.md](examples/groel_rotation/README.md) covers the complete
  fourteen-chain assembly and the slower, twenty-second biochemistry turn.
- [examples/atp_synthase_motor/README.md](examples/atp_synthase_motor/README.md) explains the
  fixed camera, membrane and cutaway. The staged rotor can overlap the frozen head.
- [examples/hexokinase_closure/README.md](examples/hexokinase_closure/README.md) describes
  ChimeraX interpolation and the short contact with staged glucose in the open structure.
- [examples/appearance_3n0g/README.md](examples/appearance_3n0g/README.md) compares the Rust
  still with Mol* and the historical Fortran illustration.

## Licenses and project notes

Project source code uses [LICENSE.LGPL-3.0](LICENSE.LGPL-3.0). Documentation, example materials
and generated previews use [LICENSE.CC-BY-4.0](LICENSE.CC-BY-4.0). The external Rust renderer
is AGPL-3.0-only and Mol* is MIT licensed. ChimeraX has separate commercial and noncommercial
terms. External applications and structural data retain their own licenses.

See [docs/HUMAN_GUIDANCE.md](docs/HUMAN_GUIDANCE.md) for teaching priorities,
[docs/DESIGN_DECISIONS.md](docs/DESIGN_DECISIONS.md) for design choices and
[docs/CHANGELOG.md](docs/CHANGELOG.md) for changes.
