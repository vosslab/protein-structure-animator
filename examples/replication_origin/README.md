# Opening the replication origin

[Watch the 18-second loop](../../docs/screenshots/replication_origin_demo.webp) or
[inspect helicase and its loader](../../docs/screenshots/replication_origin_poster.webp).

## What to watch

How does a ring get onto a strand with no free end? Watch the gap in the gold ring
beside the molecular close-up. Which strand does the right-hand helicase surround?

| Time | What changes in the drawing |
| --- | --- |
| 0-5 s | Green initiators bind at the origin. A small patch of DNA opens. |
| 5-11 s | A red loader opens a gold ring. Follow the teal strand through the gap. |
| 11-12 s | The view returns to both loaded helicases. The loaders leave. |
| 12-18 s | Two forks move apart. The view closes in on the right-hand fork. |

Continue with [helicase and topoisomerase](../replication_fork/README.md). That
clip follows the same fork into a stretch that is still paired.
The [seven-step teaching guide](../replication/README.md#opening-the-replication-origin)
connects this loading event to the later synthesis and chromosome-separation views.

## What the drawing simplifies

In [*E. coli* initiation](https://www.sciencedirect.com/science/article/pii/S1367593111001207),
ATP-bound DnaA helps open an AT-rich region at oriC. DnaC helps DnaB encircle
single-stranded DNA. Each DnaB tracks 5&prime; to 3&prime; on its lagging-strand
template. The upper blue template carries the leftward helicase and the lower teal
template carries the rightward one. The two DNA backbones remain continuous.

[A helicase-loader study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6450724/), especially its
Figure 6, supplies the two *E. coli* endpoint complexes used here. The adjacent gate,
strand entry, parental DNA and their timing are drawn teaching staging. The interpolated
coordinates do not establish the order of loading contacts, a strand-threading pathway,
steric validity between endpoints or a molecular rate. Spacing, protein counts and bubble
widening are also teaching choices. Fading the initiator clears the view; it does not
specify when DnaA dissociates. The drawing omits origin bending, supercoiling, details of
loader contacts, nucleotide chemistry, SSB, primase and DNA synthesis.
[Loading mechanisms vary among bacteria](https://journals.asm.org/doi/10.1128/jb.00487-22).

## Where the shapes come from

The Rust renderer draws one sphere per modeled protein alpha carbon. The animation
uses assembly 1 of each entry. The camera, scales and transitions are staged.

- **Initiator.** Green [3R8F](https://www.rcsb.org/structure/3R8F) shows an
  *Aquifex aeolicus* DnaA tetramer bound to single-stranded DNA. Chains A-D stand
  in for the initiator at the *E. coli* origin. The illustration omits DNA chain E,
  the ATP analog, magnesium and water. The deposit does not show duplex opening.
- **Helicase and loader.** The close-up uses the *E. coli* complex
  [without DNA](https://www.rcsb.org/structure/6QEL) and the
  [DNA-bound complex](https://www.rcsb.org/structure/6QEM). Chains A-F are gold
  DnaB and G-L are coral DnaC. The registered endpoint interpolation begins only
  after the teal strand has entered the adjacent authored gate (8.1-10.0 s). It
  matches 4,062 polymer C-alpha sites from the 4,092 selected 6QEL and 4,104
  selected 6QEM sites, using author chain, `label_seq_id`, and component identity.
  Proper registration uses 2,290 anchors: A-E residues 181-468 and G-K residues
  45-220. Their registration RMSD is 6.956337 A. Domain-aware interpolation splits
  A-F at residue 170. The rendering omits nucleotides, magnesium and 6QEM DNA chain
  M. The diagram on the right isolates one strand.

At release, the two departing copies use registered static subsets of 6QEM: A-F
(2,670 C-alpha sites) and G-L (1,434 sites). Their withdrawal and opacity are authored.
[4ESV](https://www.rcsb.org/structure/4ESV) first appears in the next, fork chapter;
it is not a continuation of the 6QEL-to-6QEM coordinate motion. See the
[fork selections and omissions](../replication_fork/README.md#where-the-shapes-come-from).

## Rebuild

Follow the [SVG setup](../../docs/INSTALL.md#svg-tools-for-the-replication-series).
Run these commands in Bash from the checkout root.

```bash
bash examples/showcase/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 builders/build_replication_origin.py --illustrate "$illustrate"
```

The [builder](../../builders/build_replication_origin.py) writes to
`output/replication_origin/`. Open `animation.svg` in a browser or edit the
ten-second view in `loading.svg`. Use `animation.mp4` for slides. The folder also
contains `animation.webp`, `animation.gif`, `poster.webp`, PNG frames, native SVG
and JSON settings for static poses, and `render.json` with source, renderer and motion
records. Each requested interpolation progress is retained as
`helicase_load-<progress>.cif`, with matching `.json` settings and `.svg` drawing;
the record identifies its source hash, normalized progress and frames that use it.

## Two-minute sketch check

On paper, draw a short bubble in a circular bacterial chromosome. Suppose the
initiator works but both helicase rings stay shut outside the bubble. Sketch
the result and explain whether the two forks can advance. Work alone for 45 seconds,
compare with a partner for 45 seconds, then spend 30 seconds revising.

**Instructor check.** Look for a local opening, intact backbones and two unloaded
rings. The bubble cannot expand by DnaB movement. If a drawing cuts the DNA to
admit a ring, replay the loading step and ask which structure opens.

## Structural and teaching record

- **Source selection.** The [input manifest](../showcase/inputs.sha256) identifies
  the original coordinates. 3R8F, 6QEL and 6QEM contribute 1,276, 4,092 and 4,104
  alpha carbons. The entries list 20, 204 and 202 unobserved or zero-occupancy
  residues respectively. Missing regions remain absent.
- **Motion provenance.** The 6QEL-to-6QEM pair is an experimental-endpoint
  interpolation, not an open-ring measurement or a molecular trajectory. Its selected
  sites, omissions, anchors, group split, proper-registration determinant and RMSD are
  recorded in `render.json`; every interpolated CA-only CIF is paired with native JSON
  and SVG output.
- **Projection.** Every visible sphere center in the four native views matched a
  projected alpha carbon within 0.001 SVG unit. All rotations had determinant +1.
- **Appearance.** The initial review included the initiator, the gap around the teal
  strand, the two departing helicases and the transition to the right-hand fork.

The series [VERIFICATION.md](../replication/VERIFICATION.md) separates coordinate,
visual, encoded-media, playback and sampled-reproduction evidence. The
[seven-step teaching guide](../replication/README.md) carries the current series context
and delivery instructions.
