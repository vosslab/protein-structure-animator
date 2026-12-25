# Building teaching animations

Browse the published previews for [DNA replication](animations/REPLICATION.md),
[molecular motion](animations/MOTIONS.md), [virus capsids](animations/CAPSIDS.md),
[molecular structures](animations/STRUCTURES.md) and [molecular machines](animations/MACHINES.md).
To filter, pause or scrub the showcase clips, [build the local browser gallery](#compare-several-molecules).
For the chaptered reel, [build the ten motion studies](#build-the-molecular-motion-studies).

Use Bash at the checkout root. Install the tools and download the inputs for the collection
you want to build. [INSTALL.md](INSTALL.md)

## Render one animation

Run an individual animation script from [builders/](../builders/). Use
[build_trypsin.py](../builders/build_trypsin.py) to look into a binding pocket.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Open `output/showcase/3PTB/animation.mp4`. The camera rocks around the pink ligand over
ten seconds. The other files in that directory serve different purposes.

| File | Use |
| --- | --- |
| `animation.mp4` | H.264 video on white for a player or slide deck |
| `animation.webp` | Transparent browser loop at quality 95 |
| `animation.gif` | Loop on white with a limited palette |
| `poster.webp` | Transparent selected teaching frame for a static slide |
| `render.json` | Deposit, native input and executable identities, atom count, crop, dimensions and timing |

In LibreOffice Impress, insert one MP4 per slide. Only the first movie played when we
put all twelve on one slide. Use the [browser gallery](#compare-several-molecules) for
side-by-side motion. See the [playback notes](tools/MEDIA.md#check-each-delivery-separately).

[examples/showcase/README.md](../examples/showcase/README.md) lists the original twelve builders
and [CAPSIDS.md](../examples/showcase/CAPSIDS.md) lists the nine capsid builders.
Substitute the script you want. Hemoglobin and collagen write to
`output/quaternary/2HHB/` and `output/quaternary/1BKV/`. The other ten in the original
gallery use `output/showcase/<ID>/`. Each capsid keeps its frames, scenes and render record in
`output/showcase/<ID>/` and writes its [numbered media](#compare-the-nine-capsids) separately.
Rebuilding a clip replaces its generated media. A shorter rebuild removes surplus numbered frames
and scene files from the previous render.

If the input or renderer changes during frame rendering, the builder stops before
encoding. Rerun that builder once both files are stable.

## Build the replication series

Use the [SVG tools](INSTALL.md#svg-tools-for-the-replication-series) and the reviewed inputs.

```bash
source source_me.sh && python3 -m examples.replication.render --illustrate "$illustrate"
```

The command builds seven bacterial 20 fps loops, the separate 20 fps type IB companion and
`output/replication/replication.mp4`, a 112-second chaptered H.264 film. The seven bacterial
chapters make the film. `output/replication_top1/` holds the 18-second type IB companion.
Each delivery folder contains its animated SVG, MP4, WebP, GIF, poster, editable stills, native
pose SVGs and `render.json`. Coordinate-motion chapters also contain generated C-alpha `.cif`
samples. `render.json` records the original source hashes, registration or hinge settings, and the
sample hashes and frame use. Each builder's `CHAPTER` sets its still times in seconds and
chooses the still for both the poster and the SVG fallback. Run an individual builder when
revising one lesson. See the sequence, teaching prompts and structural limits in the
[replication teaching guide](../examples/replication/README.md). [STRUCTURES.md](../examples/replication/STRUCTURES.md)
records the selected deposits and omissions.

Optionally, build the protein-only reel from the same sources after the chaptered sequence.
See [examples/replication/README.md](../examples/replication/README.md#watch-the-proteins-move)
for its teaching focus.

```bash
source source_me.sh && python3 builders/build_replication_closeups.py --illustrate "$illustrate"
```

## Build the molecular motion studies

With the [native renderer](INSTALL.md#native-rust-renderer) and
[motion study fonts and SVG tools](INSTALL.md#fonts-for-molecular-motion-studies), build
the ten 15-second studies and the silent 2-minute 30-second chaptered reel.

```bash
bash examples/molecular_motions/download_inputs.sh
source source_me.sh && python3 -m examples.molecular_motions.render --illustrate "$illustrate"
```

Open `output/molecular_motions/motions.mp4` and pause on each opening question. Individual
clips, transparent WebP loops and posters are in `output/molecular_motions/<slug>/`.
For the chapter times, single-study commands and reel-only assembly, see the
[motion study teaching guide](../examples/molecular_motions/README.md).

## Compare several molecules

Use the [SVG label tools](INSTALL.md#svg-tools-for-capsid-labels) for the capsid comparison.
The collection command renders all 21 individual clips and the synchronized capsid comparison,
then publishes the local galleries beside the media.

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

## Compare the nine capsids

Open `output/showcase/capsids.html` after either build. In the full gallery, open
`output/showcase/index.html#capsids` or select **Virus capsids**. The nine views start paused
at the fivefold vertex. Under **Lattice class**, choose **Class II** to compare the equal steps
of cowpea chlorotic mottle virus `(1, 1)` and Sputnik `(3, 3)`. Use **5-fold Vertex**,
**2-fold Edge midpoint** or **3-fold Face center** to pause at the center of the corresponding
hold. Choose **Play together** to resume the tour.

Choose **Watch the synchronized comparison** for one video that keeps all nine views on the
same frame. For a slide deck, insert `output/showcase/capsids.mp4` as a single movie or
use `output/showcase/capsids_poster.webp` as a still.

Each individual tour uses a stem in `output/showcase/capsids/` that combines its triangulation
number, short name and PDB ID. For example, HK97 uses `T07_HK97_1OHG` and STIV uses
`pT31_STIV_3J31`. Add `.mp4`, `.webp` or `.gif` for a loop, or `_poster.webp` for the static view.

To build just the nine tours, their gallery and the comparison movie and poster, use the same
[SVG label tools](INSTALL.md#svg-tools-for-capsid-labels) and run this command.

```bash
source source_me.sh && python3 -m examples.showcase.render_capsids --illustrate "$illustrate"
```

See [CAPSIDS.md](../examples/showcase/CAPSIDS.md) for teaching questions and coat selections,
and [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md) for lattice geometry and terminology.

## Change a camera angle

In [build_trypsin.py](../builders/build_trypsin.py), `face_site` aims at benzamidine.
`angles[0] += 26` offsets the center of the view. `swing=22` sets how far the camera moves
in degrees on each side. For a smaller arc, try `swing=12` and rerun just that script.
Check the ligand at both extremes and watch the loop restart. A wider swing can hide it.

Omit `swing` for a full turn, as in [build_hemoglobin.py](../builders/build_hemoglobin.py).
For a camera that eases toward a target and back, see `return_views` in
[build_nucleosome.py](../builders/build_nucleosome.py). Each builder sets its own colors
and camera angles. The gallery scene defaults are in [views.py](../protein_animator/views.py).
The [animation builder recipes](tools/ANIMATION_BUILDERS.md) cover atom rules, reveals and whole
scenes. For checking or encoding existing frames, see [MEDIA.md](tools/MEDIA.md).
