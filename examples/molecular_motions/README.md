# Molecular motion studies

Start with the looping previews and stills in [MOTIONS.md](../../docs/animations/MOTIONS.md).
For classroom playback, build and open the silent, 2-minute 30-second reel
`output/molecular_motions/motions.mp4`. Seek by chapter or open a single 15-second
`output/molecular_motions/<slug>/animation.mp4` to pause and replay the comparison.

## Watch and predict

Pause on the opening question before the answer appears. Ask students to point to a feature in
the whole structure and predict what will change in the close-up. Resume to compare the labeled
poses. The state and source appear at the top right, with the question or answer caption at the
bottom. Replay to check the prediction against the same two fixed views.

| Reel start | Study | Watch for | Builder |
| ---: | --- | --- | --- |
| 0:00 | Hemoglobin | When oxygen binds, which contact opens and which comes together? | [hemoglobin](../../builders/build_motion_hemoglobin.py) |
| 0:15 | GroEL | Which chamber has more room inside, the open one or the one with the lid? | [groel](../../builders/build_motion_groel.py) |
| 0:30 | Uracil-DNA glycosylase | When DNA binds, do the pocket loops move closer or farther apart? | [udg](../../builders/build_motion_udg.py) |
| 0:45 | Ribosome | When the large subunit turns, which end of the tRNA changes sites? | [ribosome](../../builders/build_motion_ribosome.py) |
| 1:00 | Nucleosome | When one DNA end peels away, will the nearby histone loop follow it? | [nucleosome](../../builders/build_motion_nucleosome.py) |
| 1:15 | Proteasome | What do the pore loops grip, the ubiquitin tag or the protein it marks? | [proteasome](../../builders/build_motion_proteasome.py) |
| 1:30 | Taq polymerase | Which part of Taq moves to enclose the gold nucleotide? | [taq](../../builders/build_motion_taq.py) |
| 1:45 | LacI | Does IPTG bind where operator DNA binds, or does it bind elsewhere? | [laci](../../builders/build_motion_laci.py) |
| 2:00 | SERCA | Which side of the membrane gains access to the calcium sites? | [serca](../../builders/build_motion_serca.py) |
| 2:15 | Adenylate kinase | Will one binding domain close toward the CORE, or will both? | [adk](../../builders/build_motion_adk.py) |

The opening prediction occupies 0-3.5 s in every chapter. Standalone loops return to the opening
question at 14 s. The reel holds the final explanation to the end of each 15-second chapter.
Add each time below to the reel start to find it in the combined film.

- **Endpoint interpolation.** Hemoglobin, GroEL, Taq and adenylate kinase hold the first
  deposited pose at 3.5-6.5 s, show an illustrative interpolation at 6.5-9.5 s, and hold the
  second deposited pose at 9.5-14 s. Use the endpoint holds for evidence about the structures.
  The intermediate shapes and playback speed are instructional choices.
- **Registered experimental poses.** The other six studies cut between two or three
  structural poses. Each explanation hold keeps its coordinates fixed, with eased visual
  emphasis over the first 0.6 s where a focus layer is present. Ribosome, proteasome, LacI
  and SERCA cut at 7 s, then replay both poses in order from 11-14 s. Glycosylase and
  nucleosome cut at 7 s and 10.5 s. The cut order and hold lengths are for teaching.

See [STRUCTURES.md](STRUCTURES.md) for deposit IDs, selections, alignment and figure limits.
See [VERIFICATION.md](VERIFICATION.md) for coordinate, visual, playback and rebuild evidence.

## Prepare the inputs

Work in Bash from the checkout root. Follow [INSTALL.md](../../docs/INSTALL.md) for Python,
FFmpeg and the native Goodsell renderer. Use `rsvg-convert` for the drawn backdrops
(`brew install librsvg` on macOS). For the intended caption and label typography, install
Atkinson Hyperlegible Next and check that fontconfig resolves it.

```bash
rsvg-convert --version
fc-match -f '%{family}\n' 'Atkinson Hyperlegible Next'
bash examples/molecular_motions/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
```

Set `illustrate` to your local executable if the sibling checkout lives elsewhere. The
[download_inputs.sh](download_inputs.sh) script retrieves missing RCSB entries listed in
[inputs.txt](inputs.txt) plus biological assembly 1 for oxyhemoglobin (2DN1). It validates
and preserves deposited files in `output/inputs/`.

## Build the studies

Render one study by running its builder. This example writes the hemoglobin study.

```bash
source source_me.sh && python3 builders/build_motion_hemoglobin.py --illustrate "$illustrate"
```

Build all ten in order and assemble the reel in one command. [render.py](render.py) runs each
builder in a fresh process.

```bash
source source_me.sh && python3 -m examples.molecular_motions.render --illustrate "$illustrate"
```

When all ten study frame sets and receipts are present, assemble just the reel. Rerun this after
rebuilding a single study to include its updated frames in the combined film.

```bash
source source_me.sh && python3 -m examples.molecular_motions.render --reel-only
```

Refresh the gallery from completed study renders with Pillow's WebP support.
The capture script writes 960 x 540 transparent WebP previews and posters in
`docs/animations/motions/`. Add `--slug hemoglobin`, or another slug from the table, to
refresh a single pair. [capture_motion_studies.py](../../devel/capture_motion_studies.py)

```bash
source source_me.sh && python3 devel/capture_motion_studies.py
```

## Use and restore outputs

| Artifact | Use |
| --- | --- |
| `output/molecular_motions/motions.mp4` | Seekable classroom reel with ten chapter markers. |
| `output/molecular_motions/<slug>/animation.mp4` | 1600 x 900 classroom clip on white, at 20 frames per second. |
| `output/molecular_motions/<slug>/animation.webp`, `animation.gif` | 800 x 450 continuous loops. WebP retains alpha and GIF uses a white background. |
| `output/molecular_motions/<slug>/poster.webp` | Full-size still from the final labeled hold. |
| `output/molecular_motions/<slug>/frames/`, `scenes/` | Composited RGBA PNG frames and editable native scene JSON with derived mmCIF selections, exposure PNGs and crop metadata. |
| `output/molecular_motions/<slug>/render.json` | Completion receipt with input and renderer hashes, camera settings, pose and phase times, poster frame and per-scene coordinate hashes. |
| `output/molecular_motions/render.json` | Reel receipt with chapter times, the zero-based study frame held at each chapter end and the study receipt hashes. |

Save the original inputs, renderer and receipts to restore a specific run. Compare their SHA-256
hashes with the receipts before rebuilding. To restore a working copy from scratch, run the
downloader, build the reel, then capture the gallery if needed. With a newer deposit revision,
use the structure notes to review the builder's chain mappings, selected sites and alignment,
then repeat the affected verification checks. Keep edits to teaching cues and molecular
selections in the builders so the next render can recreate them.
