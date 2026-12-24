# Seven steps at a bacterial fork

The [DNA replication gallery](../../docs/animations/REPLICATION.md) follows one teaching
path from origin loading through decatenation in seven short, protein-centered views.
The structural selections and their limits are in [STRUCTURES.md](STRUCTURES.md).

## Watch as one story

| Chapter | Start | Time | Watch for | Pause and predict |
| --- | ---: | ---: | --- | --- |
| [Opening the replication origin](#opening-the-replication-origin) | 0:00 | 18 s | 5.6 s open DnaB; 6.65 s strand entry; 8.1 s closure; 10.95 s DnaC release | Which template will the right-hand DnaB encircle? |
| [Opening a DNA replication fork](#opening-a-dna-replication-fork) | 0:18 | 22 s | 10.1 s breaks; 12.3 s passage; 15.1 s resealing | Which DNA segment crosses the gate? |
| [Protecting strands and making primers](#protecting-strands-and-making-primers) | 0:40 | 14 s | 1.4 s SSB grip; 5.1 s DnaG; 6.1 s RNA growth; 9.1 s free 3&#8242; end | Which end can Pol III extend? |
| [Loading a clamp and extending the leading strand](#loading-a-clamp-and-extending-the-leading-strand) | 0:54 | 14 s | 3.3 s clamp closure; 6.05 s loader release; 7.2 s Pol III; 8.4 s extension | Why can Pol III stay at the growing end? |
| [Making Okazaki fragments](#making-okazaki-fragments) | 1:08 | 14 s | 5.2 s first release; 7.7 s next engagement; 10.9 s release; 11.8 s nick | Which way does each new fragment grow? |
| [Replacing primers and sealing nicks](#replacing-primers-and-sealing-nicks) | 1:22 | 14 s | 3.3 s replacement; 7.5 s nick; 9.6 s clasp; 10.7 s sealing | Which two ends does ligase join? |
| [Converging forks and separating chromosomes](#converging-forks-and-separating-chromosomes) | 1:36 | 16 s | 9 s passage; 10.8 s resealing; 12 s separation | What passes through the opened gate? |

The chaptered film is 112 seconds. It preserves the final completed state at each
chapter boundary. Each standalone loop fades before restarting, which makes it suitable
for a repeated classroom display.

The linked WebP previews loop continuously. Use the stills in the gallery or pause a local MP4
from [the rebuild](#rebuild-the-sequence). Each **Watch for** time is relative to the start of
its standalone `output/replication_<chapter>/animation.mp4`. In the combined film, add the cue
to the chapter's **Start** time. For example, the 9 s cue in the final chapter is at 1:45.

The separate 18-second human Top1 comparison writes to `output/replication_top1/animation.mp4`.

## Watch the proteins move

<a href="../../docs/animations/replication_closeups_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="../../docs/animations/replication_closeups_poster.webp">
    <img src="../../docs/animations/replication_closeups_demo.webp" width="896"
      alt="Eight protein close-ups. A teal Pol III tau fragment approaches an orange beta clamp, a gold Klenow loop moves, and the light human Top1 cap moves toward its fixed catalytic side.">
  </picture>
</a>

Watch the teal Pol III tau fragment approach the orange clamp at 20 s, the gold Klenow loop
A734-758 at 25 s, and the light human Top1 cap move toward its fixed catalytic side at 35 s.
For instructors, the reel presents eight five-second shots with held endpoints and fixed framing
so moving elements are easy to spot. The reel uses five deposited pairs and three illustrative
hinges for gyrase, Topo IV, and the separate human Top1 companion. The
[MolMovDB approach](https://academic.oup.com/nar/article/31/1/478/2401462) inspired the comparison.
Intermediate models are prepared locally. Timing is illustrative, and the reel uses no external
trajectories or server.

## Full series color key and poses

Blue and teal identify the two parental DNA strands. Violet identifies daughter DNA or Topo IV.
Green identifies SSB, DnaA or Pol III. Gold identifies DnaB. Magenta identifies DnaG.
Orange identifies the beta clamp. Amber identifies Pol I. Raspberry identifies ligase.
Vermilion identifies RNA.

The sequence magnifies one local protein action at a time. Chapters 3 and 4 use
separate template examples. Leading and lagging synthesis occur concurrently in cells.

Each builder writes the editable poses listed below. Its static SVG fallback, full-size
poster and reduced-motion gallery poster use the named teaching pose. The chaptered film is
`output/replication/replication.mp4`; each standalone builder writes its loop, poster, named
stills, native pose settings, and render record in its own `output/replication_<chapter>/` folder.

| Chapter | Editable teaching poses |
| --- | --- |
| 1 | `loading_open.svg`, `loading.svg` |
| 2 | `grooves.svg`, `fork.svg`, `gyrase_breaks.svg`, `gyrase_passage.svg`, `gyrase_resealed.svg` |
| 3 | `ssb_bound.svg`, `priming.svg`, `primer.svg` |
| 4 | `clamp_open.svg`, `clamp_loaded.svg`, `polymerase_extending.svg` |
| 5 | `engaging_first.svg` at 2.7 s, `releasing_first.svg` at 5.5 s, `second_cycle.svg`, `fragments.svg` first unobscured at 11.9 s (frame 238) |
| 6 | `replacement.svg`, `nick.svg`, `sealed.svg` |
| 7 | `linked.svg`, `strand_passage.svg`, `separated.svg` |

## Opening the replication origin

Watch [the loop](../../docs/animations/replication_origin_demo.webp). Watch DnaC hold DnaB
open, then watch DnaB encircle the entering template before DnaC releases.

**Predict.** How can the ring surround DNA when the chromosome has no free end?

**Answer.** DnaC holds DnaB open long enough for an exposed single strand to enter its
central channel. The ring closes around that strand, then DnaB can move 5&#8242; to 3&#8242;
on its lagging-strand template. Ring loading preserves chromosome continuity.

At the origin, DnaA first opens a short AT-rich patch. DnaC then loads DnaB onto the
exposed strand. The green DnaA, coral DnaC, gold DnaB, bubble and motion combine deposited protein
views with authored staging. The [origin note](../replication_origin/README.md) identifies
the structures, species choices and omitted molecules.

## Opening a DNA replication fork

Watch [the loop](../../docs/animations/replication_fork_demo.webp). Look for the breaks,
passage and resealing at 10.1, 12.3 and 15.1 s.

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
[18-second Top1 companion](../../docs/animations/replication_top1_demo.webp) show the nick,
swivel and resealing near 5, 9 and 15 s. These are approximate viewing cues. Top1 holds the
nicked teal strand's 3&#8242; phosphate through Tyr723. Its free 5&#8242; OH
end swivels around the continuous blue strand. Every base remains in the diagram, and the helix
loses one turn in this example. Human type IB Top1 then reseals its own nick.

Gyrase and Topo IV are type IIA topoisomerases. Each makes a four-base staggered cut in both
backbones, passes an intact duplex segment through the gate and reseals both backbones. Gyrase
passes a segment of the same DNA molecule to relieve positive supercoils ahead of the fork. Topo
IV passes a segment of the other daughter chromosome to resolve a chromosome link.

## Protecting strands and making primers

Watch [the loop](../../docs/animations/replication_priming_demo.webp). The captions mark SSB
protection at 1.4 s, DnaG binding at 5.1 s, RNA growth at 6.1 s, and the usable free 3&#8242; end
at 9.1 s.

**Predict.** Which primer end gives Pol III the place to begin synthesis?

**Answer.** Primase makes RNA 5&#8242; to 3&#8242;. Its free 3&#8242; end gives Pol III a
hydroxyl that can be extended with DNA. SSB helps keep exposed template DNA available,
and primase can arrive while SSB remains bound elsewhere on the template.

This chapter presents one local template-protection and primer event. SSB releases this localized
view before the DnaG approach; that staged handoff makes the primer end visible, rather than
reporting an SSB exchange pathway. The frame leaves out the complete primosome and RNA product
coordinates. See the
[chapter 3 record](STRUCTURES.md#chapter-3-priming) and
[priming builder](../../builders/build_replication_priming.py).

## Loading a clamp and extending the leading strand

Watch [the loop](../../docs/animations/replication_leading_demo.webp). Watch the clamp close,
remain loaded after the loader leaves, and tether Pol III at the growing end.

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

Watch [the loop](../../docs/animations/replication_lagging_demo.webp). The 11.8-s caption cues
the remaining nick. `fragments.svg` is first unobscured at 11.9 s, frame 238, once Pol III has
released.

**Predict.** Why does Pol III move left while helicase moves right?

**Answer.** Polymerases extend 5&#8242; to 3&#8242;. The lagging template therefore
needs repeated primers as the fork exposes more template, and each Okazaki fragment
extends away from the fork. The leading and lagging reactions proceed concurrently in
vivo. This magnified view leaves out the lagging-template loop that coordinates their geometry.

The two cycles make the repeated priming rule visible. The reverse endpoint change at each
release stages Pol III leaving the product; it is not a measured departure pathway or rate.
The frame keeps the primer's usable 3&#8242; terminus visible above the enzyme and omits the
lagging-template loop that coordinates these reactions in cells.
See the [chapter 5 record](STRUCTURES.md#chapters-4-and-5-clamp-and-pol-iii) and
[lagging-strand builder](../../builders/build_replication_lagging.py).

## Replacing primers and sealing nicks

Watch [the loop](../../docs/animations/replication_maturation_demo.webp). Watch Pol I replace
the primer, then find the nick that LigA clasps and seals.

**Predict.** Why can the daughter strand still have a break after RNA has been replaced?

**Answer.** DNA replacement leaves a nick between adjacent nucleotides. Ligase makes
the phosphodiester bond that joins the upstream 3&#8242; OH to the downstream 5&#8242;
phosphate. The strand then becomes continuous.

The selected 8OOY protein is a Klenow-region Pol I construct. Its N-terminal
5&#8242;-nuclease domain lies outside the construct, so the RNA flap and removal sequence
are an authored mechanism drawing. The short "Moving loop" label localizes the selected Pol I
feature during replacement; it does not claim a measured loop trajectory. The
[chapter 6 record](STRUCTURES.md#chapter-6-maturation) gives the construct limit and the LigA
source. See the
[maturation builder](../../builders/build_replication_maturation.py).

## Converging forks and separating chromosomes

Watch [the loop](../../docs/animations/replication_termination_demo.webp). At 9 s, look for the
intact duplex end-on as it passes through the purple gate. Resealing follows at 10.8 s, and the
daughter chromosomes separate at 12 s.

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

Each native protein drawing begins with an original deposited mmCIF input. Five clips register
matched protein endpoints: 6QEL to 6QEM for DnaB-DnaC, 4MZ9 to 1EYG for SSB, 8VAL to 8VAQ for
the clamp loader, 5FKU to 5FKV for Pol III, and 8OOY to 8OO6 for Pol I. Those interpolations
compare selected endpoint poses; they do not measure a path or timing. Gyrase, Topo IV, and the
human Top1 companion instead use three authored internal hinges to make a local gate or cap
action legible. The shared [structure record](STRUCTURES.md) gives bacterial sources, chains,
experimental method, omitted molecules, missing-model evidence and construct limits; the
[TYPE_IB.md](TYPE_IB.md) guide gives the corresponding Top1 boundary. DNA, RNA, arrivals,
departures, interactions, paths and timing are authored instructional staging.

The [VERIFICATION.md](VERIFICATION.md) record separates coordinate, visual, media, and application
evidence. See its [application results](VERIFICATION.md#applications). Current browser and windowed
Impress playback have not been tested.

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
The downloader validates the entry IDs and coordinates in the original mmCIF files.
Each chapter records the hashes of its source files. The complete command builds the seven
bacterial chapters and the separate human Top1 companion. Only the seven bacterial chapters
enter `output/replication/replication.mp4`.

```bash
bash examples/showcase/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 -m examples.replication.render --illustrate "$illustrate"
```

Optionally, build the 40-second protein reel at `output/replication/protein_motion.mp4` after
the chaptered sequence.

```bash
source source_me.sh && python3 builders/build_replication_closeups.py --illustrate "$illustrate"
```

Use the generated MP4 for a continuous classroom showing. Each [builder](../../builders/) can
also render one chapter when its focused editable still or loop is needed.
The optional close-up command writes `output/replication/protein_motion.mp4`; it leaves the
seven-chapter film and independent human Top1 companion unchanged.
