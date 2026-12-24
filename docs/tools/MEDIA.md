# Delivery media

FFmpeg encodes frame sequences. Verify the science and playback separately.
See the [FFmpeg documentation](https://ffmpeg.org/ffmpeg.html),
[formats](https://ffmpeg.org/ffmpeg-formats.html) and [licensing](https://ffmpeg.org/legal.html).
The local Homebrew build includes GPL components. This project distributes no FFmpeg binary.

## Check or encode frames

[encode_loop.py](../../tools/encode_loop.py) expects consecutive PNGs starting at
`frame_000.png`. All frames must have the same even width and height. Missing or extra
frames fail the count check. The defaults are 125 frames at 25 fps. Classroom builders
supply `--count` and `--fps` automatically.

| Sequence | Frames | Frames per second | Duration |
| --- | --- | --- | --- |
| [Replication origin](../../examples/replication_origin/README.md) slide media | 360 | 20 | 18 seconds |
| Replication origin animated SVG and gallery preview | 180 samples | 10 | 18 seconds |
| [Replication fork](../../examples/replication_fork/README.md) slide media | 440 | 20 | 22 seconds |
| Replication fork animated SVG and gallery preview | 220 samples | 10 | 22 seconds |
| Replication priming, leading, lagging or maturation | 280 each | 20 | 14 seconds each |
| Replication termination | 320 | 20 | 16 seconds |
| Human Top1 type IB companion | 360 | 20 | 18 seconds |
| Replication series film | 2,240 | 20 | 112 seconds |
| Replication protein-only reel | 800 | 20 | 40 seconds |
| ATP synthase, hexokinase or short GroEL | 125 | 25 | 5 seconds |
| [Blue-and-gold GroEL course turn](../../examples/groel_rotation/README.md#twenty-second-course-turn) | 500 | 25 | 20 seconds |
| Ten structures in `output/showcase/` | 160 | 16 | 10 seconds |
| Hemoglobin in `output/quaternary/2HHB/` | 150 | 10 | 15 seconds |
| Collagen-like peptide in `output/quaternary/1BKV/` | 300 | 20 | 15 seconds |
| [Nine capsid tours](../../examples/showcase/CAPSIDS.md) and their synchronized comparison | 240 each | 20 | 12 seconds each |

The first command prints the validated width and height without writing media.
The other two re-encode trypsin and GroEL. By default, encoding replaces the media in the frame
directory's parent.

```bash
source source_me.sh && python3 tools/encode_loop.py output/showcase/3PTB/frames --count 160 --check-only
source source_me.sh && python3 tools/encode_loop.py output/showcase/3PTB/frames --count 160 --fps 16
source source_me.sh && python3 tools/encode_loop.py output/groel_rotation_oxillustrate/frames
```

The standalone encoder writes H.264 MP4 with yuv420p and faststart, animated WebP,
palette GIF and a static WebP poster. It uses the names `animation.mp4`, `animation.webp`,
`animation.gif` and `poster.webp` by default. Set `--output-stem` to a destination path without
an extension to choose a different directory and basename. The encoder appends `.mp4`, `.webp`,
`.gif` and `_poster.webp` to that stem. The capsid builders use this option for the numbered files
in `output/showcase/capsids/`.

`--poster-frame` selects the zero-based source PNG used for the poster and defaults to frame 0.
Replication builders pass their selected teaching frame, so
their static delivery matches the SVG fallback and reduced-motion view. GIF and WebP request
continuous looping.
Enable repeat in the MP4 player. For the 20-second GroEL course delivery,
[biochem.py](../../examples/groel_rotation/biochem.py) checks 500 frames, then uses
FFmpeg to encode the 640 x 640 opaque WebP at 25 fps and quality 82. The file is
`output/biochem_groel/animation.webp`.

Use `--image-max-side` to reduce the file size of animated WebP and GIF downloads.
It fits both inside the pixel limit, preserving aspect ratio up to even-pixel rounding
and keeping the source frame rate. Capsid builders use `--image-max-side 420` at 20 fps.
The MP4 and poster keep the full frame dimensions for the gallery and slides.

The chaptered MP4s use a keyframe at each chapter start. See the
[chaptered film workflow](ANIMATION_BUILDERS.md#stage-a-mechanism).

## Transparency and previews

The shared encoder uses WebP quality 95 for full-size loops and posters
(`-quality 95` in FFmpeg's `libwebp_anim` and `quality=95` in Pillow).
The preview capture helper uses `quality=90` for loops and stills, matching the
[screenshot setting](../REPO_STYLE.md#screenshot-format) of `cwebp -q 90`.
Both settings compress color and preserve alpha. For transparent delivery, start from
transparent PNG frames. MP4 and GIF composite onto white.

Run `source source_me.sh && python3 tests/e2e/e2e_encode_alpha.py` to check the
codecs. A square moves between two frames. The check covers the area it leaves
clear, partial transparency, opaque white foreground and the white background in
GIF and MP4. The [original ATP report](../active_plans/reports/atp_synthase_encoder.md)
records measurements from the earlier lossless encoder.

Transparent source examples use `output/groel_rotation_alpha/frames` and
`output/hexokinase_closure_alpha/frames`; ATP uses `output/atp_synthase_motor/frames`.
The three transparent [molecular machine loops](../animations/MACHINES.md) each use
60 samples totaling five seconds at 12 fps average.
Fixed canvases are 480 x 720 ATP, 640 x 480 GroEL and 360 x 540 hexokinase. See
[atp_synthase_gallery.md](../active_plans/reports/atp_synthase_gallery.md) for crops and checks.
A preview uses one union crop across the full motion, including outlines and labels, with one
fixed aspect and scale. Paste RGBA without an extra mask: applying alpha twice changes edge
coverage. Inspect all decoded frames and composites over light
and dark backgrounds. Actual browser motion, reduced-motion fallback and replay remain separate
acceptance checks; a synthetic codec pass does not establish them.

## Refresh the gallery previews

Run the [classroom build](../USAGE.md#compare-several-molecules) or the
[replication series build](../USAGE.md#build-the-replication-series) first.
Run the capture helper at the checkout root with Pillow's WebP support enabled.

```bash
source source_me.sh && python3 devel/capture_readme_visuals.py
```

[capture_readme_visuals.py](../../devel/capture_readme_visuals.py) refreshes the available
loops and reduced-motion stills in [animations/](../animations/). It leaves the Markdown
and previews without local sources alone. For the five-second ATP synthase, short GroEL and Mol*
hexokinase loops, capture requires a completed render record and all 125 sequential PNGs.
A partial render leaves the published loop and its still in place.

The [twelve classroom loops](../animations/STRUCTURES.md)
use the builders' existing crops, scaled to fit within 192 x 192 pixels. Hemoglobin keeps
every frame. The other eleven use every second frame. This preserves each loop's
duration at 8 or 10 fps. A selected frame shows
the feature in the reduced-motion view, even when the first frame hides it.

For the blue-and-gold GroEL course preview, run the
[course build](../../examples/groel_rotation/README.md#twenty-second-course-turn) before capture.
The helper reads `output/biochem_groel/render.json` and uses every second opaque PNG frame.
It writes `groel_course_demo.webp` and `groel_course_poster.webp` at 384 x 384 pixels and
quality 90. The preview uses 250 samples at 80 ms per sample to play the full 20-second turn.
The still shows source frame 0.

The [capsid preview pairs](../animations/capsids/) use the same numbered stems as the individual
tours, with `_demo.webp` and `_poster.webp` suffixes. Each loop fits within 336 x 336 pixels and
samples every second frame at 10 fps. The all-nine `capsid_comparison_demo.webp` samples
`output/showcase/capsids.mp4` at 10 fps and scales its 1920 x 1080 layout to 1152 x 648.
Each reduced-motion still shows the opening fivefold view.

The eight [replication chapter previews](../animations/REPLICATION.md#opening-the-replication-origin)
include seven bacterial chapters and a separate human Top1 comparison. They keep the full
diagrams at 896 x 448 pixels and sample every second frame. Their selected stills are the
reduced-motion images. WebP
may combine identical frames and retain their total display time. The
[replication series verification](../../examples/replication/VERIFICATION.md) records the series
evidence.

The [local classroom gallery](../../examples/showcase/README.md#build-the-gallery) plays the full MP4s.
Keep each documentation preview file under 20 MiB.
The [original classroom verification](../../examples/showcase/README.md#verification-on-2026-12-23)
records media and playback checks for the twelve original loops.

Keep the input frames and native sessions until delivery and reproduction checks pass.
Modern FFmpeg versions can differ in animated WebP decoding; Pillow is also used to inspect frame
count and per-frame durations. GIF palette conversion can introduce color changes and larger files.

The canonical GroEL frames come from [OXILLUSTRATE.md](OXILLUSTRATE.md). The retained Mol*
alternative uses `output/groel_rotation/frames`. The historical Rust integration passed Chromium
WebP, GIF and MP4 motion checks, including a natural MP4 loop, and actual LibreOffice 26.2.7.3
MP4 slideshow motion.
Exact Impress pacing and new animated WebP insertion were not tested. The GIF/blank-WebP Impress
observations below describe the earlier Mol* outputs.

The current [atp_synthase_playback.md](../active_plans/reports/atp_synthase_playback.md) records
actual Chromium/Firefox alpha gallery motion, reduced-motion posters and responsive layout PASS,
plus visible new ATP MP4 motion in a real Impress slideshow. These application checks do not
measure exact display pacing or establish animated WebP/alpha support in Impress.

## Check each delivery separately

Inspect a poster, intermediate frames, endpoint geometry and the seam. Decode all MP4 frames with
FFmpeg; inspect GIF/WebP frame count, total duration, dimensions and loop flags with Pillow.
Then check real browser image animation and MP4 playback. A browser's successful image load alone
does not establish animation playback.

In LibreOffice Impress, start with **one MP4 per slide**. On macOS with Impress 26.8.4.1,
all twelve classroom movies played individually in a windowed slideshow. When all twelve
shared one slide, only the first started. Use the HTML gallery to play several at once.

Media support depends on the installation. In [earlier tests](../active_plans/reports/impress_verification.md)
with LibreOffice 26.2.7.3 on macOS, GIF and MP4 played. An animated WebP embedded as an
ODP image shape showed a blank area. GIF pacing appeared slower than MP4. Neither test
measured the slideshow frame rate.
