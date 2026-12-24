# Opening a DNA replication fork

[Watch the 22-second loop](../../docs/screenshots/replication_fork_demo.webp) or
[open the builder](../../builders/build_replication_fork.py).

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Gold helicase at the fork and purple topoisomerase on the tighter duplex ahead](../../docs/screenshots/replication_fork_poster.webp)](../../docs/screenshots/replication_fork_demo.webp)
<!-- screenshots:end -->

See [how the helicases load](../replication_origin/README.md) before following this fork.
The [seven-step teaching guide](../replication/README.md#opening-a-dna-replication-fork)
continues from this fork through priming, synthesis and chromosome separation.

## What to watch

First compare the wide major groove with the narrow minor groove. Hold at eight seconds
for both enzymes. The overview uses 4ESV and 6RKS with schematic DNA; the close-up makes
the purple gyrase mechanism legible.
Suggested user pause times are 10.1, 12.3 and 15.1 seconds for breaks, passage and resealing.

| Time | Follow the DNA |
| --- | --- |
| 0-2.5 s | All 51 samples show paired DNA. |
| 2.5-7.5 s | DnaB opens the fork and crowds the turns ahead. Gyrase lands by 7.5 s. |
| 8 s | Both enzymes hold in the poster pose. |
| 10.1 s | Pause for the four-base staggered breaks. |
| 12.3 s | Pause as an intact duplex segment passes through the gate. |
| 15.1 s | Pause after both backbones reseal. |
| 16-20.5 s | The overview returns and the crowded turns relax. |

## How the enzymes cooperate

The labels follow [OpenStax Biology 2e, Figure 14.14](https://openstax.org/books/biology-2e/pages/14-4-dna-replication-in-prokaryotes).
This is the rightward fork of a bacterial replication bubble. Both strands are parental.
[DnaB helicase](https://www.rcsb.org/structure/4ESV) encircles the teal lagging-strand
template and travels 5&prime; to 3&prime;. The upper blue strand runs the other way.
The purple enzyme is DNA gyrase, a bacterial type II topoisomerase.

**Opening the origin.** Negative supercoiling helps the strands separate at the origin.
In *E. coli*, DnaA opens a short AT-rich region and DnaC helps load DnaB onto exposed DNA.
The clip starts downstream of that opening. The gold enzyme enters the picture
already loaded. Its entrance represents arrival at the visible DNA segment.
The origin, loading proteins and opposite fork are offscreen. See
[origin opening](https://pubmed.ncbi.nlm.nih.gov/11254972/) and
[helicase loading](https://pmc.ncbi.nlm.nih.gov/articles/PMC3189269/).

**Keeping the fork moving.** When DNA cannot rotate freely, unwinding adds positive
torsional stress ahead. Gyrase relaxes positive supercoils while the fork advances.
[Baker and colleagues](https://pubmed.ncbi.nlm.nih.gov/3032979/) found that gyrase
allowed much more extensive DnaB unwinding in vitro. [Khodursky and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC16879/)
showed that topoisomerase IV can also support fork movement in *E. coli*.

**What the timing means.** [Live-cell imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC6326794/)
found gyrase enriched near active forks. The study measured proximity and binding
duration. The staged delay gives students time to see extra twist build up before relief begins.
One purple protein stands in for the activity of several gyrase molecules.

**Reading the gate.** Gyrase is a type IIA topoisomerase. The close-up begins from the
deposited purple 6RKS AB/CD core and uses authored DNA. It opens that core with a rigid
hinge around a chosen exit-side anchor: AB rotates -13.5 degrees and CD +13.5 degrees.
This is an explanatory opening, not a deposited open conformer or a measured pathway.
The film cuts to the close-up before this opening begins and reseals the gate before
unwinding resumes. It shows reversible four-base staggered breaks in both backbones. The
upper blue strand runs 3&#8242; left to 5&#8242; right. The lower teal strand runs 5&#8242; left to
3&#8242; right. The new 5&#8242; end of the upper strand is on the left fragment. The new 5&#8242; end
of the lower strand is on the right fragment. The enzyme holds those two ends through its
active-site tyrosines. An intact segment of the same DNA molecule passes through the
transient gate. Both backbones reseal before the film returns to twist relief.
[Gyrase structural work](https://pmc.ncbi.nlm.nih.gov/articles/PMC1347280/) and
[strand-passage work](https://pmc.ncbi.nlm.nih.gov/articles/PMC17530/) support the mechanism.
The [human Top1 companion](../replication/TYPE_IB.md) separately shows one nick, swivel and
resealing.

**Reading the grooves.** The two backbones of [B-DNA](https://pmc.ncbi.nlm.nih.gov/articles/PMC8465297/)
leave unequal gaps around the helix. The opening marks span the wider and narrower
gaps between the strands facing you. The drawing offsets the backbones by 32 degrees
each from opposite positions to exaggerate the difference at classroom size.
The marks fade before unwinding begins.

**Reading the bracket.** DNA can store strain as extra twist of the strands or as
writhe, where the whole duplex coils around itself. The diagram exaggerates only
the twist. The bracket measures the drawn spacing of one turn. It cannot give the
supercoiling density or the duration of an enzyme cycle. See [DNA topology and topoisomerases](https://pmc.ncbi.nlm.nih.gov/articles/PMC5418509/).
The drawing omits DNA wrapping, single-strand binding proteins and DNA synthesis. The gate,
cuts, passage and resealing are explanatory staging around one deposited protein pose.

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
| `grooves.svg` | Editable opening view with both grooves labeled |
| `fork.svg` | Editable overview of both enzymes held at eight seconds and selected for the poster |
| `gyrase_breaks.svg` | Editable close-up with both staggered backbone breaks visible |
| `gyrase_passage.svg` | Editable close-up with intact duplex passage through the gate |
| `gyrase_resealed.svg` | Editable close-up after both backbones reseal |
| `animation.mp4` | H.264 video on white at 20 fps for a slide |
| `animation.webp`, `animation.gif` | Transparent quality-95 WebP and white-background GIF |
| `poster.webp` | The selected `fork.svg` teaching pose at eight seconds |
| `4ESV.svg`, `6RKS.svg` | Editable helicase and gyrase drawings in their bound orientations |
| `4ESV.json`, `6RKS.json` | Native settings for the two bound poses |
| `gyrase_gate-<progress>.cif` | CA-only 6RKS coordinates for each authored hinge progress |
| `gyrase_gate-<progress>.json`, `.svg` | Native settings and editable drawing for that same progress |
| `render.json`, `frames/` | Source and renderer hashes, motion record, timing and the 440 transparent frames |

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
  The close-up's AB/CD hinge is authored around an exit-side anchor; 6RKS does not
  provide an experimental open-gate endpoint.

The [SVG library](../../protein_animator/svg.py) places the projected binding sites
on a 1280 x 640 canvas. The builder draws a right-handed helix with one continuous
path per backbone in the overview. The close-up adds the staged type IIA gate, with a
continuous transported duplex segment. The diagram uses screen units. Labels show polarity
along the displayed segment. The camera holds the overview at eight seconds, moves into the
gyrase mechanism from eight through sixteen seconds, then returns to the relaxed overview.

## Evidence and limits

- **Source selection.** Both records report unmutated proteins. The six DnaB chains
  supply 2,552 alpha carbons. The four gyrase chains supply 1,416. The deposits list
  172 and 1,942 unobserved or zero-occupancy residues, respectively, for those chains.
- **Projection.** Compared all projected alpha-carbon centers in both bound poses
  against the original coordinates with hidden disks retained for this check.
  Differences were under 0.001 SVG unit after rounding. Both camera rotations have
  determinant +1. All visible circles in the editable still mapped back to their chains.
- **Motion provenance.** `fork.svg` is the 8.0-second poster pose. The film cuts before
  the authored 6RKS hinge opens and returns only after resealing. Suggested user pause times
  are 10.1 seconds for breaks, 12.3 seconds for passage and 15.1 seconds for resealing.
  `render.json` records the fixed pivot, axis, signed rotations and every per-progress CIF,
  JSON and SVG handoff. These files document a reproducible illustration, not an open
  gyrase conformer or kinetic measurement.

The series [VERIFICATION.md](../replication/VERIFICATION.md) records coordinate, visual,
encoded-media, playback and sampled-reproduction evidence. Its
[browser and native-media results](../replication/VERIFICATION.md#applications) supplement that
record. Uninterrupted windowed Impress playback remains unverified.

The [seven-step teaching guide](../replication/README.md) carries the current series
context and delivery instructions.

Return to the [README showcase](../../README.md#opening-a-dna-replication-fork).
