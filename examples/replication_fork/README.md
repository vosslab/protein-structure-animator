# Opening a DNA replication fork

[Watch the 14-second loop](../../docs/screenshots/replication_fork_demo.webp) or
[open the builder](../../builders/build_replication_fork.py).

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Gold helicase at the fork and purple topoisomerase on the tighter duplex ahead](../../docs/screenshots/replication_fork_poster.webp)](../../docs/screenshots/replication_fork_demo.webp)
<!-- screenshots:end -->

## What to watch

Watch the gold helicase while the purple topoisomerase relieves strain.
Does the fork stop moving when the bracket starts to widen?

| Time | Follow the DNA |
| --- | --- |
| 0-3 s | A short stretch opens. Helicase encircles the lower strand as topoisomerase binds paired DNA ahead. |
| 3-8 s | The fork moves right. The solid bracket spans one turn. The dashed end shows its starting width. |
| 8-11 s | The bracket widens as topoisomerase relieves strain. Helicase keeps separating the strands. |
| 11-14 s | The spacing holds as the fork advances. The scene fades for replay. |

## How the enzymes cooperate

The labels follow [OpenStax Biology 2e, Figure 14.14](https://openstax.org/books/biology-2e/pages/14-4-dna-replication-in-prokaryotes).
This is the rightward fork of a bacterial replication bubble. Both strands are parental.
[DnaB helicase](https://www.rcsb.org/structure/4ESV) encircles the teal lagging-strand
template and travels 5&prime; to 3&prime;. The upper blue strand runs the other way.
The purple enzyme is DNA gyrase, a bacterial type II topoisomerase.

**Opening the origin.** Negative supercoiling helps the strands separate at the origin.
In *E. coli*, DnaA opens a short region and DnaC helps load DnaB onto exposed DNA.
The clip leaves these proteins and the opposite fork out of view. See
[origin opening](https://pubmed.ncbi.nlm.nih.gov/11254972/) and
[helicase loading](https://pmc.ncbi.nlm.nih.gov/articles/PMC3189269/).

**Keeping the fork moving.** When DNA cannot rotate freely, unwinding adds positive
torsional stress ahead. Gyrase relaxes positive supercoils while the fork advances.
[Baker and colleagues](https://pubmed.ncbi.nlm.nih.gov/3032979/) found that gyrase
allowed much more extensive DnaB unwinding in vitro. [Khodursky and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC16879/)
showed that topoisomerase IV can also support fork movement in *E. coli*.

**What the timing means.** [Live-cell imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC6326794/)
found gyrase enriched near active forks. The study measured proximity and binding
duration. It did not establish synchronized loading with helicase. Overlapping arrivals
illustrate the two jobs happening together. One purple protein stands in for the activity
of several gyrase molecules.

**Reading the bracket.** DNA can store strain as extra twist of the strands or as
writhe, where the whole duplex coils around itself. The diagram exaggerates only
the twist. The bracket measures the drawn spacing of one turn. It cannot give the
supercoiling density or the duration of an enzyme cycle. See [DNA topology and topoisomerases](https://pmc.ncbi.nlm.nih.gov/articles/PMC5418509/).
The drawing omits DNA wrapping, cleavage, strand passage, resealing, single-strand
binding proteins and DNA synthesis.

## Rebuild

Follow the [Python and SVG setup](../../docs/INSTALL.md) first. From the checkout root
in Bash, point `renderer_dir` at the Rust project.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --bin illustrate --manifest-path "$renderer_dir/Cargo.toml"
illustrate="$renderer_dir/target/release/illustrate"
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_replication_fork.py --illustrate "$illustrate"
```

Find the following in `output/replication_fork/`.

| File | Use |
| --- | --- |
| `animation.svg` | Self-contained browser animation at 10 fps with a still fallback |
| `fork.svg` | Editable drawing of both enzymes at eight seconds |
| `animation.mp4` | H.264 video on white at 20 fps for a slide |
| `animation.webp`, `animation.gif` | Transparent quality-95 WebP and white-background GIF |
| `poster.webp` | The opening frame before either enzyme arrives |
| `4ESV.svg`, `6RKS.svg` | Editable helicase and gyrase drawings in their bound orientations |
| `4ESV.json`, `6RKS.json` | Native settings for the two bound poses |
| `render.json`, `frames/` | Source and renderer hashes, timing and the 280 transparent frames |

## Where the shapes come from

The Rust `illustrate` command draws one enlarged sphere per modeled alpha carbon.
The [input manifest](../showcase/inputs.sha256) identifies the unmodified mmCIF files.
The two proteins come from different organisms and experiments. Their scales and
paths are independent illustration choices. No measured trajectory connects them.

- **Helicase.** [4ESV](https://www.rcsb.org/structure/4ESV) is an X-ray structure of
  *Geobacillus stearothermophilus* DnaB. Assembly 1 supplies author chains A-F.
  The axis follows the pore around DNA strand V. The other hexamer, both deposited
  DNA strands, GDP, aluminum fluoride, calcium, MES and water are omitted.
  Residue A344 uses alternate B, since A has zero occupancy.
- **Topoisomerase.** [6RKS](https://www.rcsb.org/structure/6RKS) is a cryo-EM model
  of the DNA binding and cleavage core of *E. coli* gyrase trapped with gepotidacin.
  Assembly 1 supplies GyrA chains A and C and GyrB chains B and D. The central sugars
  of DNA fragments E-H locate the binding site. The diagram omits the fragments and
  drug. Only the modeled core appears. Neither protein has missing regions filled in.

The [SVG library](../../protein_animator/svg.py) places the projected binding sites
on a 1280 x 640 canvas. The builder draws a right-handed helix with one continuous
path per backbone, changes which strand passes in front and leaves the duplex to the
right of gyrase fixed. The diagram uses screen units. Labels show polarity along the
displayed segment. Protein silhouettes cover the schematic strands at the binding sites.

## Verification on 2026-12-23

- **Source selection.** Both records report unmutated proteins. The six DnaB chains
  supply 2,552 alpha carbons. The four gyrase chains supply 1,416. The deposits list
  172 and 1,942 unobserved or zero-occupancy residues, respectively, for those chains.
- **Projection.** Compared all projected alpha-carbon centers in both bound poses
  against the original coordinates with hidden disks retained for this check.
  Differences were under 0.001 SVG unit after rounding. Both camera rotations have
  determinant +1. All visible circles in the editable still mapped back to their chains.
- **Appearance.** Inspected the developing fork, overlapping arrivals, bracket and restart.
  The bracket spans 182 screen units at rest, about 145 at peak compression and 182
  after relief. The direction arrow waits until there is room between the strands.
- **Media.** Decoded the full MP4, WebP, GIF and README preview. Each ran for 14 seconds.
  Alpha matched all 280 source frames, all 140 resized preview samples and both stills.
  WebP combined identical frames during holds. The full-size WebP uses 17.8 MiB
  at quality 95. The README preview uses 6.96 MiB at quality 90.
- **Playback.** Chrome 159 and Firefox 162 played the vector loop and selected the
  README still with reduced motion enabled. Checked the local README at desktop and
  phone widths. One live pass sampled 140 of 140 states in Chrome and 138 in Firefox.
  Seeking in Firefox reached all 140. Use the 20 fps MP4 for smoother slide playback.
  LibreOffice Impress 26.8.4.1 on macOS played that file and restarted it in a windowed
  slideshow with looping enabled.
- **Rebuild.** Built `illustrate` from the sibling checkout, verified the input
  hashes and ran the builder in a fresh process with an empty output folder. This run
  used `illustrate` 26.12.0 with SVG output, Python 3.12.16, librsvg 2.63.5 and FFmpeg 9.1.

Return to the [README showcase](../../README.md#opening-a-dna-replication-fork).
