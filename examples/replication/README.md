# Seven steps at a bacterial fork

The [README sequence](../../README.md#opening-the-replication-origin) uses seven short,
protein-centered views. It follows one teaching path from origin loading through
decatenation. The browser previews are checked-in media, so the sequence can be viewed
without a local render. The structural selections and their limits are in
[STRUCTURES.md](STRUCTURES.md).

## Watch as one story

| Chapter | Start | Time | Protein action | Pause and predict |
| --- | ---: | ---: | --- | --- |
| [Opening the replication origin](#opening-the-replication-origin) | 0:00 | 18 s | DnaC opens DnaB for strand entry | Which template will the right-hand DnaB encircle? |
| [Opening a DNA replication fork](#opening-a-dna-replication-fork) | 0:18 | 22 s | DnaB unwinds and gyrase passes intact DNA through a transient double-strand gate | Which DNA segment crosses the gate? |
| [Protecting strands and making primers](#protecting-strands-and-making-primers) | 0:40 | 14 s | SSB grips one template and DnaG makes RNA | Which end can Pol III extend? |
| [Loading a clamp and extending the leading strand](#loading-a-clamp-and-extending-the-leading-strand) | 0:54 | 14 s | Loader closes &beta; around a primed junction | Why can Pol III stay at the growing end? |
| [Making Okazaki fragments](#making-okazaki-fragments) | 1:08 | 14 s | DnaG and Pol III make two fragments | Which way does each new fragment grow? |
| [Replacing primers and sealing nicks](#replacing-primers-and-sealing-nicks) | 1:22 | 14 s | Pol I replaces RNA and LigA seals a nick | Which two ends does ligase join? |
| [Converging forks and separating chromosomes](#converging-forks-and-separating-chromosomes) | 1:36 | 16 s | Topo IV resolves one chromosome link | What passes through the opened gate? |

The chaptered film is 112 seconds. It preserves the final completed state at each
chapter boundary. Each standalone loop fades before restarting, which makes it suitable
for a repeated classroom display.
Blue and teal identify the two parental DNA strands. Violet identifies daughter DNA or Topo IV.
Green identifies SSB, DnaA or Pol III. Gold identifies DnaB. Magenta identifies DnaG.
Orange identifies the beta clamp. Amber identifies Pol I. Raspberry identifies ligase.
Vermilion identifies RNA.

The sequence magnifies one local protein action at a time. Chapters 3 and 4 use
separate template examples. Leading and lagging synthesis occur concurrently in cells.

Each builder writes the editable poses listed below. Its static SVG fallback, full-size
poster and reduced-motion README poster use the named teaching pose.

| Chapter | Editable teaching poses |
| --- | --- |
| 1 | `loading.svg` |
| 2 | `grooves.svg`, `fork.svg`, `gyrase_breaks.svg`, `gyrase_passage.svg`, `gyrase_resealed.svg` |
| 3 | `ssb_bound.svg`, `priming.svg`, `primer.svg` |
| 4 | `clamp_loaded.svg`, `polymerase_extending.svg` |
| 5 | `second_cycle.svg`, `fragments.svg` |
| 6 | `replacement.svg`, `nick.svg`, `sealed.svg` |
| 7 | `linked.svg`, `strand_passage.svg`, `separated.svg` |

## Opening the replication origin

Watch [the loop](../../docs/screenshots/replication_origin_demo.webp) and pause at 8 s,
when the loader opens the gold helicase ring.

**Predict.** How can the ring surround DNA when the chromosome has no free end?

**Answer.** DnaC holds DnaB open long enough for an exposed single strand to enter its
central channel. The ring closes around that strand, then DnaB can move 5&#8242; to 3&#8242;
on its lagging-strand template. Ring loading preserves chromosome continuity.

At the origin, DnaA first opens a short AT-rich patch. DnaC then loads DnaB onto the
exposed strand. The green DnaA, coral DnaC, gold DnaB, bubble and motion combine deposited protein
views with authored staging. The [origin note](../replication_origin/README.md) identifies
the structures, species choices and omitted molecules.

## Opening a DNA replication fork

Watch [the loop](../../docs/screenshots/replication_fork_demo.webp). Suggested user pause times
are 10.1, 12.3 and 15.1 s for inspecting the breaks, passage and resealing.

**Predict.** Which DNA remains continuous while gyrase opens its gate?

**Answer.** When the duplex cannot freely rotate, separating a helical duplex adds
torsional stress to the still-paired DNA ahead. Gyrase acts on that paired DNA and
can relax positive supercoils while DnaB continues to unwind. Its catalytic tyrosines
hold the 5&#8242; ends of a four-base staggered double-strand break. An intact duplex segment
passes through the gate, both backbones reseal, and the overview returns to visible twist relief.

The visible major and minor grooves, gate, cuts, passage, timing and changing turn spacing are
explanatory drawings. [Fork notes](../replication_fork/README.md) distinguish the deposited DnaB
and gyrase poses from the staged mechanism.

## Compare substrates and cuts

A primer is an RNA substrate whose free 3&#8242; OH Pol III extends. Primer replacement leaves
LigA's substrate, a nick between adjacent nucleotides. LigA joins the upstream 3&#8242; OH to the
downstream 5&#8242; phosphate. The human [Top1 guide](TYPE_IB.md) and
[18-second Top1 companion](../../docs/screenshots/replication_top1_demo.webp) show viewing pause
points near 5, 9 and 15 s for the nick, swivel and resealing. They are teaching views, not exact
onset times. Top1 holds the nicked teal strand's 3&#8242; phosphate through Tyr723. Its free 5&#8242; OH
end swivels around the continuous blue strand. Every base remains in the diagram, and the helix
loses one turn in this example. Human type IB Top1 then reseals its own nick.

Gyrase and Topo IV are type IIA topoisomerases. Each makes a four-base staggered cut in both
backbones, passes an intact duplex segment through the gate and reseals both backbones. Gyrase
passes a segment of the same DNA molecule to relieve positive supercoils ahead of the fork. Topo
IV passes a segment of the other daughter chromosome to resolve a chromosome link.

## Protecting strands and making primers

Watch [the loop](../../docs/screenshots/replication_priming_demo.webp) and pause when the
red primer first appears beside magenta DnaG.

**Predict.** Which primer end gives Pol III the place to begin synthesis?

**Answer.** Primase makes RNA 5&#8242; to 3&#8242;. Its free 3&#8242; end gives Pol III a
hydroxyl that can be extended with DNA. SSB helps keep exposed template DNA available,
and primase can arrive while SSB remains bound elsewhere on the template.

This chapter presents one local template-protection and primer event. The frame leaves
out the complete primosome, an SSB exchange pathway and RNA product coordinates. See the
[chapter 3 record](STRUCTURES.md#chapter-3-priming) and
[priming builder](../../builders/build_replication_priming.py).

## Loading a clamp and extending the leading strand

Watch [the loop](../../docs/screenshots/replication_leading_demo.webp) and pause as the
orange ring closes around the primed junction.

**Predict.** What stays with Pol III as the leading strand grows toward the fork?

**Answer.** The clamp loader places the &beta; clamp around a primer-template junction.
Pol III docks at the free 3&#8242; end and extends the daughter strand 5&#8242; to 3&#8242;.
The closed clamp tethers the polymerase to DNA.

The prior chapter's lagging-template primer and this chapter's leading-strand primer are
different substrate examples.
The open and closed clamp-loader states are structural endpoints. Their crossfade and
the growing DNA are teaching staging. See the
[chapter 4 record](STRUCTURES.md#chapters-4-and-5-clamp-and-pol-iii) and
[leading-strand builder](../../builders/build_replication_leading.py).

## Making Okazaki fragments

Watch [the loop](../../docs/screenshots/replication_lagging_demo.webp) and pause after the
second red primer appears near the moving fork.

**Predict.** Why does Pol III move left while helicase moves right?

**Answer.** Polymerases extend 5&#8242; to 3&#8242;. The lagging template therefore
needs repeated primers as the fork exposes more template, and each Okazaki fragment
extends away from the fork. The leading and lagging reactions proceed concurrently in
vivo. This magnified view leaves out the lagging-template loop that coordinates their geometry.

The two cycles make the repeated priming rule visible. They illustrate reusable
polymerase activity across both fragments.
See the [chapter 5 record](STRUCTURES.md#chapters-4-and-5-clamp-and-pol-iii) and
[lagging-strand builder](../../builders/build_replication_lagging.py).

## Replacing primers and sealing nicks

Watch [the loop](../../docs/screenshots/replication_maturation_demo.webp) and pause at the
labelled nick between the 5&#8242; phosphate and 3&#8242; OH.

**Predict.** Why can the daughter strand still have a break after RNA has been replaced?

**Answer.** DNA replacement leaves a nick between adjacent nucleotides. Ligase makes
the phosphodiester bond that joins the upstream 3&#8242; OH to the downstream 5&#8242;
phosphate. The strand then becomes continuous.

The selected 8OOY protein is a Klenow-region Pol I construct. Its N-terminal
5&#8242;-nuclease domain lies outside the construct, so the RNA flap and removal sequence
are an authored mechanism drawing. The [chapter 6 record](STRUCTURES.md#chapter-6-maturation) gives the
construct limit and the LigA source. See the
[maturation builder](../../builders/build_replication_maturation.py).

## Converging forks and separating chromosomes

Watch [the loop](../../docs/screenshots/replication_termination_demo.webp) and pause when
the teal duplex appears end on at the opened purple gate.

**Predict.** Which DNA segment moves through the gate?

**Answer.** One intact duplex passes through a transient gate in the other duplex.
Resealing changes one crossing in the linked daughter circles, allowing the circles to
separate. The movie shows one simple link and one resolving passage. Cells can carry
many topological constraints and use repeated topoisomerase events.

The purple view is a *Streptococcus pneumoniae* Topo IV fusion-protein proxy. The
linked circles, opening, passage and resealing form a schematic sequence. See the
[chapter 7 record](STRUCTURES.md#chapter-7-decatenation)
and [termination builder](../../builders/build_replication_termination.py).

## Evidence and limits

Each native protein drawing begins with an original deposited mmCIF input. The shared
[structure record](STRUCTURES.md) gives source, chains, experimental method, omitted
molecules, missing-model evidence and construct limits. DNA, RNA, arrivals, departures,
interactions, paths and timing are authored instructional staging.

Measured coordinate, visual, encoded-media, and sampled-reproduction evidence is in
[VERIFICATION.md](VERIFICATION.md). The [browser and native-media results](VERIFICATION.md#applications)
supplement that record. Uninterrupted windowed Impress playback remains unverified.

The biology follows the useful core of bacterial replication. A clamp loader places a
&beta; clamp at primed sites, and the clamp tethers Pol III for processive synthesis.
Antiparallel templates make leading synthesis co-directional with the fork and
lagging synthesis discontinuous. [Replisome Dynamics during Chromosome Duplication](https://pmc.ncbi.nlm.nih.gov/articles/PMC4231440/)
and [A Replisome's journey through the bacterial chromosome](https://pmc.ncbi.nlm.nih.gov/articles/PMC4456610/)
review these relationships. Topo IV is the principal enterobacterial decatenase after
replication, while gyrase acts mainly on topological stress ahead of forks.
[DNA Segregation in Enterobacteria](https://pmc.ncbi.nlm.nih.gov/articles/PMC10729935/)
reviews that division of work.

## Rebuild the sequence

Follow [INSTALL.md](../../docs/INSTALL.md), then work from the repository root.
The source download verifies the original coordinate hashes. The complete command builds the
seven bacterial chapters and the separate human Top1 companion. Only the seven bacterial
chapters enter `output/replication/replication.mp4`.

```bash
bash examples/showcase/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 -m examples.replication.render --illustrate "$illustrate"
```

Use each checked-in README preview for viewing the sequence in the repository. Use the
generated MP4 for a continuous classroom showing. Each [builder](../../builders/) can
also render one chapter when its focused editable still or loop is needed.
