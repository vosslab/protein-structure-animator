# GroEL rotation

A full turn shows the complete fourteen-subunit GroEL assembly with the deposited coordinates
fixed. Compare the five- and twenty-second turns in the
[GroEL gallery](../../docs/animations/MACHINES.md#groel-assembly).
See also the [Goodsell preview](oxillustrate_preview.webp) and the
[earlier Mol* preview](preview.webp).

## Reproduce

Follow [INSTALL.md](../../docs/INSTALL.md) to set `illustrate` to the Rust executable.
Use `bash examples/download_inputs.sh` for the original inputs on first setup.
Run the commands below from the repository root.

Both scripts call `groel.render_rotation` to check the expanded assembly, render the turn
and restore the native canvas using the recorded crop offsets. They share the GroEL scene
settings in [oxillustrate.json](oxillustrate.json).

### Five-second turn

```bash
source source_me.sh && python3 examples/groel_rotation/render_oxillustrate.py --illustrate "$illustrate"
source source_me.sh && python3 tools/encode_loop.py output/groel_rotation_oxillustrate/frames
```

The renderer writes 125 frames and the encoder plays them at 25 fps. The folder `output/groel_rotation_oxillustrate/`
contains `animation.webp`, `animation.gif`, `animation.mp4`, `poster.webp`, the PNG frames
and native JSON scenes, `illustrate.log` and `render.json`.

### Twenty-second course turn

```bash
source source_me.sh && python3 -m examples.groel_rotation.biochem --illustrate "$illustrate"
```

[biochem.py](biochem.py) colors one heptamer ring gold and the other blue. It renders
500 viewpoints, checks the PNG sequence and runs FFmpeg at 25 fps. Open
`output/biochem_groel/animation.webp`. This version uses an opaque white background and
lossy WebP at quality 82. The 640 x 640 frames, scenes and `render.json` stay beside it.
The [gallery course preview](../../docs/animations/groel_course_demo.webp) uses 250 samples
on a 384 x 384 canvas and keeps the full 20-second turn.

### Transparent gallery source

```bash
source source_me.sh && python3 examples/groel_rotation/render_oxillustrate.py \
  --illustrate "$illustrate" --alpha
```

This writes 125 true-alpha PNGs to `output/groel_rotation_alpha/frames/`. The native CLI
trims each PNG and saves its offsets in `scenes/frame_*_bounds.json`. The render helper
puts the pixels back at those offsets on a 640 x 640 canvas. The gallery preview uses one
union crop across all frames on a 4:3 canvas.

The earlier Mol* version remains available with `node examples/render_molstar.mjs groel_rotation`
and writes to `output/groel_rotation/`.

## Structure and assembly

The downloader saves expanded biological assembly 1 as `output/inputs/1oel_assembly1.cif`.
The asymmetric unit has seven protein chains. The expanded assembly has two heptamer rings
with author chain IDs A-G and A-2 through G-2. The animation retains the deposited R13G and
A126V construct with unresolved C-terminal residues 526-548 left absent.
[1OEL](https://www.rcsb.org/structure/1OEL), [Braig et al., 1995](https://pubmed.ncbi.nlm.nih.gov/8846220/)

For an assembly file with placeholder accession `XXXX`, the downloader and both Rust
render recipes check the polymer chain remapping against the accession-bearing asymmetric
unit in `output/inputs/1oel.cif`. Keep that file beside the expanded assembly.
[inputs.py](../../protein_animator/inputs.py)

The shared validator checks model 1 and the fourteen author chain IDs. It checks for
unexpected non-water components and alternate conformers before rendering. Waters and
hydrogen or deuterium atoms are omitted from the coordinates used for framing, matching
the native selection. `render.json` records the actual protein and omission counts and
the assembly file hash. The November 2026 input had 3,847 protein atoms per chain,
53,858 total, and 298 waters. [groel.py](../../protein_animator/groel.py)

## Five-second rotation settings

The scene uses `model: 1` and `assembly: null` to render the pre-expanded assembly.
See the native parsing and sphere identity checks in the
[structural verification report](../../docs/active_plans/reports/oxillustrate_science.md).

Use opaque illustrated atom spheres with native warm chain colors, black contours and screen-space
shadows on white. Chain colors and an oblique structural view make the assembly easier to read.
Native Euler rotation is Z then Y then X, with x angles `15 + 360*i/125`, for `i = 0..124`,
and fixed y/z angles 25/0 degrees. Native x is the vertical raster axis.
The final sample precedes the first by one angular step. A bounding sphere fixes the
orthographic scale and depth for the entire turn. The camera maps the same molecular origin
to the same image point at every angle. Equal fog endpoints disable frame-dependent fog
normalization. Shadows and outlines stay fixed.

## Verification and licensing

See [oxillustrate_render.md](../../docs/active_plans/reports/oxillustrate_render.md) for native
rendering, framing, timing and replay evidence. The historical Mol* checks remain in
[toolbox_verification.md](../../docs/active_plans/reports/toolbox_verification.md).
The historical run used oxillustrate 26.11.0 from a modified checkout. The report records
the executable and source hashes. The renderer is AGPL-3.0-only. RCSB inputs follow its
data policies. Our scripts are LGPL-3.0. Documentation and generated previews are CC-BY-4.0.
