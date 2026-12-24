# Building teaching animations

Watch the [replication fork](../README.md#opening-a-dna-replication-fork) and
[twelve structure views](../README.md#twelve-structures-in-motion) in the README.
Start with [INSTALL.md](INSTALL.md). Use Bash at the checkout root. The commands below
assume the classroom inputs are in
`output/inputs/`. Run `bash examples/showcase/download_inputs.sh` to fetch missing files.

## Render one animation

Each file in [builders/](../builders/) runs on its own. For example, use
[build_trypsin.py](../builders/build_trypsin.py) to look into a binding pocket.

```bash
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. The camera rocks around the pink ligand over
ten seconds. The other files in that directory serve different purposes.

| File | Use |
| --- | --- |
| `animation.mp4` | H.264 video on white for a player or slide deck |
| `animation.webp` | Transparent loop for a browser |
| `animation.gif` | Loop on white with a limited palette |
| `poster.webp` | Transparent first frame for a static slide |
| `render.json` | Source and executable hashes, atom count, crop, dimensions and timing |

In LibreOffice Impress, insert one MP4 per slide. Only the first movie played when we
put all twelve on one slide. Use the [browser gallery](#compare-several-molecules) for
side-by-side motion. See the [playback notes](tools/MEDIA.md#check-each-delivery-separately).

[examples/showcase/README.md](../examples/showcase/README.md) pairs each gallery builder with its
PDB ID. Substitute the script you want. Hemoglobin and collagen write to
`output/quaternary/2HHB/` and `output/quaternary/1BKV/`. The other ten use
`output/showcase/<ID>/`. Rebuilding a clip replaces its generated media. A shorter
rebuild removes surplus numbered frames and scene files from the previous render.

If the input or renderer changes during frame rendering, the builder stops before
encoding. Rerun that builder once both files are stable.

## Open a replication fork

Use the [SVG tools](INSTALL.md#svg-tools-for-the-replication-fork) and the same classroom inputs.

```bash
source source_me.sh && python3 builders/build_replication_fork.py --protein-svg "$protein_svg"
```

In `output/replication_fork/`, open `animation.svg` in a browser or insert
`animation.mp4` into a slide. The editable `fork.svg` shows both enzymes at eight
seconds. The [teaching notes](../examples/replication_fork/README.md) describe the
schematic DNA, enzyme selections and movement.

## Compare several molecules

The collection command renders all twelve clips, including any you already built. It then
copies the two gallery pages beside the media.

```bash
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html`. Select **Binding sites** and **Pause all**. Choose
**Enlarge** to scrub through one clip. Which pink highlight is a bound ligand? Which
belongs to the protein itself?

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Paused binding-site gallery showing trypsin, lysozyme and myoglobin](screenshots/showcase_binding_sites.webp)](screenshots/showcase_binding_sites.webp)
<!-- screenshots:end -->

[Enlarge the comparison](screenshots/showcase_binding_sites.webp). Trypsin shows bound
benzamidine. Lysozyme highlights Glu35 in pink and Asp52 in gold. Myoglobin fades to
show the gold iron atom in a burgundy heme.
The gallery starts paused if your browser requests reduced motion.

To compare hemoglobin with collagen, open `output/quaternary/index.html`. To build
just that pair, follow [examples/quaternary/README.md](../examples/quaternary/README.md).

## Change a camera angle

In [build_trypsin.py](../builders/build_trypsin.py), `face_site` aims at benzamidine.
`angles[0] += 26` offsets the center of the view. `swing=22` sets how far the camera moves
in degrees on each side. For a smaller arc, try `swing=12` and rerun just that script.
Check the ligand at both extremes and watch the loop restart. A wider swing can hide it.

For a full turn, see [build_hemoglobin.py](../builders/build_hemoglobin.py). It omits `swing`.
For a moving highlight, see how [build_dna.py](../builders/build_dna.py) colors paired
nucleotides. [build_gfp.py](../builders/build_gfp.py) fades the barrel by blending in
a second view of the central segment from exactly the same angle.
Keep molecule-specific choices in the builder. [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md)
explains the shared rendering steps and how to add an example. [MEDIA.md](tools/MEDIA.md)
covers checking or encoding existing frames.
