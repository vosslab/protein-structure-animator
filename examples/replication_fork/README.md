# Opening a DNA replication fork

[Watch the 14-second loop](../../docs/screenshots/replication_fork_demo.webp) or
[open the builder](../../builders/build_replication_fork.py).

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Gold helicase at the fork and purple topoisomerase on the tighter duplex ahead](../../docs/screenshots/replication_fork_poster.webp)](../../docs/screenshots/replication_fork_demo.webp)
<!-- screenshots:end -->

## What to watch

Pause before the purple protein lands. If the DNA ahead cannot turn freely, where
does the twist go as helicase separates the strands?

| Time | Follow the DNA |
| --- | --- |
| 0-3 s | A short patch opens at an origin. Gold helicase settles on the lower strand. |
| 3-7 s | The fork travels right. The same three turns now occupy a shorter stretch of paired DNA. |
| 7-10 s | Purple topoisomerase binds ahead of the fork. The bracket spanning one turn widens. |
| 10-14 s | The fork advances again. The scene fades out for replay. |

This is one side of a bacterial replication origin. DnaB helicase moves
5&prime; to 3&prime; along the lagging-strand template, shown in teal.
The upper blue strand runs the other way. The [DnaB structure](https://www.rcsb.org/structure/4ESV)
shows how its six subunits surround single-stranded DNA.

Unwinding constrained DNA builds positive torsional stress ahead of the fork.
DNA gyrase is a bacterial type II topoisomerase that can relieve that stress.
The bracket exaggerates the change in local spacing to make the effect visible.
It does not measure supercoiling or count turns removed per catalytic cycle.
See [DNA Topoisomerases](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575854/).

The order of arrival and the pause separate the two jobs for teaching. The opposite
fork, origin initiators, helicase loader, single-strand binding proteins and DNA
synthesis are outside the scene. The drawing omits DNA wrapping, transient cleavage,
strand passage and resealing. Both colored strands are parental.

## Rebuild

Follow the [Python and SVG setup](../../docs/INSTALL.md) first. From the checkout root
in Bash, point `renderer_dir` at the Rust project.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --example protein_svg --manifest-path "$renderer_dir/Cargo.toml"
protein_svg="$renderer_dir/target/release/examples/protein_svg"
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_replication_fork.py --protein-svg "$protein_svg"
```

Find the following in `output/replication_fork/`.

| File | Use |
| --- | --- |
| `animation.svg` | Self-contained browser animation at 10 fps with a still fallback |
| `fork.svg` | Editable drawing of both enzymes at eight seconds |
| `animation.mp4` | H.264 video on white at 20 fps for a slide |
| `animation.webp`, `animation.gif` | Transparent loop and white-background loop, respectively |
| `poster.webp` | The opening frame before either enzyme arrives |
| `4ESV.json`, `6RKS.json` | Native settings for the two bound poses |
| `render.json`, `frames/` | Source and renderer hashes, timing and the 280 transparent frames |

## Where the shapes come from

The Rust `protein_svg` exporter draws one enlarged sphere per modeled alpha carbon.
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

Return to the [README showcase](../../README.md#opening-a-dna-replication-fork).
