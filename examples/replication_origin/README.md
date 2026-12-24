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

[Structures of the helicase and loader](https://pmc.ncbi.nlm.nih.gov/articles/PMC6450724/)
inform the open-ring illustration. The gate, strand entry, parental DNA and motion
are drawn. The timing, spacing, protein counts and widening of the bubble are
teaching choices. Fading the initiator clears the view. It does not specify when
DnaA dissociates. The drawing omits origin bending, supercoiling, the details of
loader contacts, nucleotide chemistry, SSB, primase and DNA synthesis.
[Loading mechanisms vary among bacteria](https://journals.asm.org/doi/10.1128/jb.00487-22).

## Where the shapes come from

The Rust renderer draws one sphere per modeled protein alpha carbon. The animation
uses assembly 1 of each entry. The camera, scales and transitions are staged.

- **Initiator.** Green [3R8F](https://www.rcsb.org/structure/3R8F) shows an
  *Aquifex aeolicus* DnaA tetramer bound to single-stranded DNA. Chains A-D stand
  in for the initiator at the *E. coli* origin. The illustration omits DNA chain E,
  the ATP analog, magnesium and water. The deposit does not show duplex opening.
- **Helicase and loader.** The close-up dissolves from the *E. coli* complex
  [without DNA](https://www.rcsb.org/structure/6QEL) to the
  [DNA-bound complex](https://www.rcsb.org/structure/6QEM). Chains A-F show gold
  DnaB and G-L show coral DnaC. The rendering omits nucleotides, magnesium and
  the DNA in 6QEM chain M. The diagram on the right isolates one strand.

Both final gold proteins reuse the same Rust SVG projection of [4ESV](https://www.rcsb.org/structure/4ESV),
a DnaB hexamer from *Geobacillus stearothermophilus*. The upper copy rotates 180 degrees
in the picture plane. See the [fork selections and omissions](../replication_fork/README.md#where-the-shapes-come-from).
The change of species illustrates the move from loading to unwinding. No measured
trajectory connects these structures.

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
contains `animation.webp`, `animation.gif`, `poster.webp`, PNG frames, the native
settings and SVG files for each protein pose and the source and renderer hashes in `render.json`.

## Two-minute sketch check

On paper, draw a short bubble in a circular bacterial chromosome. Suppose the
initiator works but both helicase rings stay shut outside the bubble. Sketch
the result and explain whether the two forks can advance. Work alone for 45 seconds,
compare with a partner for 45 seconds, then spend 30 seconds revising.

**Instructor check.** Look for a local opening, intact backbones and two unloaded
rings. The bubble cannot expand by DnaB movement. If a drawing cuts the DNA to
admit a ring, replay the loading step and ask which structure opens.

## Initial structural checks

- **Source selection.** The [input manifest](../showcase/inputs.sha256) identifies
  the original coordinates. 3R8F, 6QEL and 6QEM contribute 1,276, 4,092 and 4,104
  alpha carbons. The entries list 20, 204 and 202 unobserved or zero-occupancy
  residues respectively. Missing regions remain absent.
- **Projection.** Every visible sphere center in the four native views matched a
  projected alpha carbon within 0.001 SVG unit. All rotations had determinant +1.
- **Appearance.** The initial review included the initiator, the gap around the teal
  strand, the two departing helicases and the transition to the right-hand fork.

The [seven-step teaching guide](../replication/README.md) carries the current series
context and delivery instructions.
