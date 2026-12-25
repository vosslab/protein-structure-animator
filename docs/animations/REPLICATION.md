# DNA replication

[Animation highlights](../../README.md#animation-highlights) | **DNA replication** | [Virus capsids](CAPSIDS.md) |
[Molecular structures](STRUCTURES.md) | [Molecular machines](MACHINES.md) | [Molecular motions](MOTIONS.md)

Follow a bacterial chromosome from the first opening at its origin to two separate daughter
circles. Each loop zooms in on one job, from threading a strand into helicase to making and
joining short stretches of DNA. Use the questions to make a prediction before you watch.

[Open the origin](#opening-the-replication-origin) &rarr;
[Open the fork](#opening-a-dna-replication-fork) &rarr;
[Protect and prime](#protecting-strands-and-making-primers) &rarr;
[Extend the leading strand](#loading-a-clamp-and-extending-the-leading-strand) &rarr;
[Make Okazaki fragments](#making-okazaki-fragments) &rarr;
[Replace and seal](#replacing-primers-and-sealing-nicks) &rarr;
[Separate the chromosomes](#converging-forks-and-separating-chromosomes)

[Human Top1 comparison](#human-top1-comparison) | [Protein close-ups](#watch-the-proteins-move) |
[112-second film timeline](../../examples/replication/README.md#watch-as-one-story) |
[Rebuild the series](../../examples/replication/README.md#rebuild-the-sequence)

The WebP previews loop continuously, with a still linked below each clip. Times are relative to
the start of each clip. To pause at a cue, open the MP4 from the rebuild. Chapter clips are in
`output/replication_<chapter>/animation.mp4`. The companions are in
`output/replication_top1/animation.mp4` and `output/replication/protein_motion.mp4`. In the combined
film, add each chapter's start time from the timeline to its cue time.

The animations use deposited protein structures, interpolated endpoint comparisons, and drawn
DNA and RNA. Gate and cap hinges, strand motions, and timings are staged for teaching. See the
[structural sources](../../examples/replication/STRUCTURES.md),
[evidence and limits](../../examples/replication/README.md#evidence-and-limits), and
[verification record](../../examples/replication/VERIFICATION.md).

## Opening the replication origin

How can a protein ring surround a strand of a circular chromosome?

<a href="replication_origin_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_origin_poster.webp">
    <img src="replication_origin_demo.webp" width="896"
      alt="Green DnaA opens a DNA bubble. Coral DnaC holds a gold DnaB ring open while a teal template strand enters.">
  </picture>
</a>

DnaA opens an AT-rich patch. Watch DnaC hold gold DnaB open at 5.6 s, the single strand enter
at 6.65 s, and the ring start to close at 8.1 s. At 10.95 s DnaC begins to release, leaving
DnaB around the lagging-strand template it will follow 5&#8242; to 3&#8242;. Look for the
right-hand helicase again at the fork.

[Teaching notes and rebuild](../../examples/replication_origin/README.md) |
[Origin builder](../../builders/build_replication_origin.py) |
[Still of helicase and loader](replication_origin_poster.webp)

## Opening a DNA replication fork

Where does the extra twist go as helicase opens the duplex?

<a href="replication_fork_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_fork_poster.webp">
    <img src="replication_fork_demo.webp" width="896"
      alt="Wide and narrow grooves alternate along DNA. Gold helicase separates the strands while purple gyrase cuts both backbones, passes an intact duplex segment through the gate, and reseals the cuts.">
  </picture>
</a>

Watch turns crowd ahead of gold DnaB, then find purple gyrase bound at 8 s. At 10.1 s, look for
the four-base staggered cut. Gyrase holds the two 5&#8242; ends with its catalytic tyrosines.
Follow an intact duplex segment of the same DNA through the gate at 12.3 s and see both cuts
resealed by 15.1 s. The solid and dashed turn widths show the relief of positive supercoiling.

[Teaching notes and rebuild](../../examples/replication_fork/README.md) |
[Fork builder](../../builders/build_replication_fork.py) |
[Still of both enzymes before the cuts](replication_fork_poster.webp) |
[Compare the Top1 swivel](#human-top1-comparison)

## Protecting strands and making primers

Which end of the RNA primer can Pol III extend?

<a href="replication_priming_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_priming_poster.webp">
    <img src="replication_priming_demo.webp" width="896"
      alt="Green SSB grips the exposed teal template. Magenta DnaG then makes a short red RNA primer with a labeled free three-prime end.">
  </picture>
</a>

SSB grips the exposed template at 1.4 s and releases this local view before DnaG arrives at
5.1 s. The red RNA grows 5&#8242; to 3&#8242; from 6.1 s. Find the free 3&#8242; OH at
9.1 s, where Pol III can begin adding DNA. The staged handoff keeps the primer end in view.
SSB can remain bound elsewhere on the template.

[Teaching guide](../../examples/replication/README.md#protecting-strands-and-making-primers) |
[Priming builder](../../builders/build_replication_priming.py) |
[Still of the primed template](replication_priming_poster.webp)

## Loading a clamp and extending the leading strand

What keeps Pol III with the growing strand after the loader leaves?

<a href="replication_leading_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_leading_poster.webp">
    <img src="replication_leading_demo.webp" width="896"
      alt="An orange beta clamp closes around a primed DNA junction. Green Pol III docks at the free three-prime end and moves right as the leading strand grows.">
  </picture>
</a>

The orange &beta; clamp closes at 3.3 s and stays around DNA when the loader leaves at 6.05 s.
Pol III docks at 7.2 s. From 8.4 s the clamp tethers it as it extends the leading strand
5&#8242; to 3&#8242; toward the fork. This clip uses a separate leading-strand primer.

[Teaching guide](../../examples/replication/README.md#loading-a-clamp-and-extending-the-leading-strand) |
[Leading-strand builder](../../builders/build_replication_leading.py) |
[Still of the loaded clamp](replication_leading_poster.webp)

## Making Okazaki fragments

Why does each lagging-strand fragment grow away from the advancing fork?

<a href="replication_lagging_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_lagging_poster.webp">
    <img src="replication_lagging_demo.webp" width="896"
      alt="Gold helicase moves right at the fork. From red RNA primers, green Pol III extends two purple DNA fragments to the left.">
  </picture>
</a>

Pol III can only extend 5&#8242; to 3&#8242;, so each newly exposed stretch needs its own primer.
Watch Pol III release at 5.2 s, engage the next primer at 7.7 s, and release again at 10.9 s.
The caption flags the remaining nick at 11.8 s. See it unobscured at 11.9 s. Leading and lagging
synthesis happen together in cells.

[Teaching guide](../../examples/replication/README.md#making-okazaki-fragments) |
[Lagging-strand builder](../../builders/build_replication_lagging.py) |
[Still of the second fragment growing](replication_lagging_poster.webp)

## Replacing primers and sealing nicks

What still needs to be joined once DNA has replaced the RNA primer?

<a href="replication_maturation_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_maturation_poster.webp">
    <img src="replication_maturation_demo.webp" width="896"
      alt="Amber Pol I replaces the red RNA primer with purple DNA. Raspberry LigA grasps the nick between a labeled three-prime hydroxyl and five-prime phosphate and seals it.">
  </picture>
</a>

Pol I replaces the primer with DNA from 3.3 s. The highlighted loop marks the Pol I region in
the staged replacement view. The depicted Klenow construct omits the 5&#8242;-nuclease domain.
Find the nick at 7.5 s, then see LigA clasp the upstream 3&#8242; OH and downstream 5&#8242;
phosphate at 9.6 s and seal the bond at 10.7 s.

[Teaching guide](../../examples/replication/README.md#replacing-primers-and-sealing-nicks) |
[Maturation builder](../../builders/build_replication_maturation.py) |
[Still of ligase at the nick](replication_maturation_poster.webp)

## Converging forks and separating chromosomes

Why can circular daughter chromosomes stay linked even after their forks meet?

<a href="replication_termination_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_termination_poster.webp">
    <img src="replication_termination_demo.webp" width="896"
      alt="Two circular daughter chromosomes are linked. Purple Topo IV opens a gate in one duplex, passes the other duplex through, and reseals the gate so the circles can separate.">
  </picture>
</a>

Topo IV acts at a crossing. At 9 s, look for one intact daughter duplex end-on as it
passes through the gate in the other daughter. Both backbones reseal at 10.8 s and the circles
separate at 12 s. This schematic shows a single resolving passage. Cells can need repeated
topoisomerase events.

[Teaching guide](../../examples/replication/README.md#converging-forks-and-separating-chromosomes) |
[Termination builder](../../builders/build_replication_termination.py) |
[Still of duplex passage](replication_termination_poster.webp)

## Human Top1 comparison

Which backbone stays continuous while human Top1 relaxes the duplex?

<a href="replication_top1_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_top1_poster.webp">
    <img src="replication_top1_demo.webp" width="896"
      alt="Human Top1 nicks the teal backbone. Its free end swivels around the continuous blue backbone. Top1 then reseals the nick.">
  </picture>
</a>

In this separate 18-second clip, human type IB Top1 holds the teal strand's 3&#8242; phosphate
through Tyr723. The free 5&#8242; OH swivels around the continuous blue strand. The ruler drops
from four turns to three, the bases stay paired, and Top1 reseals the nick. Look near 5 s,
9 s, and 15 s for the nick, swivel, and rejoined backbone.

Bacterial gyrase and Topo IV are type IIA enzymes. They cut both backbones with a four-base
stagger, pass a duplex through the gate, and reseal both cuts.

[Type IB teaching notes](../../examples/replication/TYPE_IB.md) |
[Top1 builder](../../builders/build_replication_top1.py) |
[Still of Top1 at the nick](replication_top1_poster.webp)

## Watch the proteins move

Which parts shift when the view stays fixed?

<a href="replication_closeups_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="replication_closeups_poster.webp">
    <img src="replication_closeups_demo.webp" width="896"
      alt="Eight protein close-ups include teal Pol III tau approaching an orange clamp, a gold Klenow loop shifting, and a light Top1 cap moving toward its fixed catalytic side.">
  </picture>
</a>

The 40-second reel holds each endpoint in eight five-second shots. Look for teal Pol III tau
approaching the orange clamp at 20 s, the gold Klenow loop A734-758 at 25 s, and the light human
Top1 cap moving toward its fixed catalytic side at 35 s. Five shots interpolate between
deposited endpoints. Three illustrate hinges in gyrase, Topo IV, and human Top1.

[Protein reel notes](../../examples/replication/README.md#watch-the-proteins-move) |
[Close-ups builder](../../builders/build_replication_closeups.py) |
[Still from the close-ups](replication_closeups_poster.webp)

[Back to animation highlights](../../README.md#animation-highlights) |
[Explore virus capsids](CAPSIDS.md)
