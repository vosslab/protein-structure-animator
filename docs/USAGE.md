# Building teaching animations

Start with [INSTALL.md](INSTALL.md). Use Bash at the checkout root and set `illustrate`
to your native executable. The commands below assume the classroom inputs are in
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

[examples/showcase/README.md](../examples/showcase/README.md) pairs every builder with its
PDB ID. Substitute the script you want. Hemoglobin and collagen write to
`output/quaternary/2HHB/` and `output/quaternary/1BKV/`. The other ten use
`output/showcase/<ID>/`. Rebuilding a clip replaces its generated media.

If the input or renderer changes during frame rendering, the builder stops before
encoding. Rerun that builder once both files are stable.

## Compare several molecules

The collection command renders all twelve clips, including any you already built. It then
copies the two gallery pages beside the media.

```bash
source source_me.sh && python3 -m examples.showcase.render --illustrate "$illustrate"
```

Open `output/showcase/index.html`. Select **Binding sites** and **Pause all**. Choose
**Enlarge** to scrub through one clip. Can students tell which pink highlight is a bound
ligand and which marks two residues of the protein?

<!-- screenshots:begin (managed by screenshot-docs) -->
[![Paused binding-site gallery showing trypsin, lysozyme and myoglobin](screenshots/showcase_binding_sites.webp)](screenshots/showcase_binding_sites.webp)
<!-- screenshots:end -->

[Enlarge the comparison](screenshots/showcase_binding_sites.webp). Trypsin shows bound
benzamidine. Lysozyme highlights Glu35 and Asp52. Myoglobin shows heme in burgundy.
The gallery starts paused if your browser requests reduced motion.

To compare hemoglobin with collagen, open `output/quaternary/index.html`. To build
just that pair, follow [examples/quaternary/README.md](../examples/quaternary/README.md).

## Change a camera angle

In [build_trypsin.py](../builders/build_trypsin.py), `face_site` aims at benzamidine.
`angles[0] += 26` offsets the center of the view. `swing=22` sets how far the camera moves
in degrees on each side. For a smaller arc, try `swing=12` and rerun just that script.
Check the ligand at both extremes and watch the loop restart. A wider swing can hide it.

For a full turn, see [build_dna.py](../builders/build_dna.py). It omits `swing`.
Keep molecule-specific choices in the builder. [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md)
explains the shared rendering steps and how to add an example. [MEDIA.md](tools/MEDIA.md)
covers checking or encoding existing frames.
