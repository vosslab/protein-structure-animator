# Capsid gallery verification

The December 24, 2026 checks covered nine fixed-structure symmetry tours, their
synchronized comparison and two offline gallery pages. The coat selections, omissions
and teaching interpretation are in [CAPSIDS.md](CAPSIDS.md). All nine catalog entries
agreed with the atlas on triangulation number, lattice steps and published media stem.
[docs/VIRUS_CAPSIDS.md](../../docs/VIRUS_CAPSIDS.md)

## Coordinates and camera

A separate program linked against the Rust renderer library imported each original mmCIF
and prepared five saved production scenes per coat. Frames 000, 082 and 148 sample the holds.
Frames 057 and 239 sample the turns. An independent mmCIF parse matched the source IDs, author
and label chain and residue IDs, residue names and coordinates of all 29,444 selected model 1
polymer C-alpha sites.

Across 45 scenes, all 8,833,200 prepared spheres matched the expected source site and
assembly 1 copy. The comparison applied the raw deposited affine operations, including
translation, and reproduced the projected row, column and depth within 5.97e-13 px.
The sampled radii and near-plane clearance matched the scene settings. Each tour held
one scale, and the largest lateral offset from an independently fitted assembly center
was 4.77e-7 &Aring;. The camera matrices had determinant +1.

Symmetry sightlines use the nearest proper rotations of the deposited operators. CCMV's
slightly nonorthogonal raw matrices gave residuals up to 6.93e-4 in the sightline
calculation. The proper rotations reproduced the fivefold, twofold and threefold
stabilizers, with a largest fixed-axis residual of 2.54e-7 across the five audited
close-up cameras. The three CCMV plate scenes matched their held tour scenes. The
Sputnik and STIV close-ups kept their threefold scene settings and set the scale to
3.5 px/&Aring; for both. The coordinate audit used the full deposited affine matrices
throughout. The plate methods are in [README.md](../../docs/figures/capsid_plates/README.md).

The twofold walk audit independently projected 41 markers from deposited chain
centroids and assembly operations. All marker centers fell on foreground pixels
across the 288 held PNGs. The audit checked crop restoration, the quarter-turn of
each tile, walk direction, marker shapes and path colors up to SVG rasterization.
The largest discrepancy in the emitted SVG marker centers was 0.0060 px.

## Media and visual review

FFmpeg 9.1 and Pillow 13.0.0 read 58 delivery assets and all 2,160 normalized RGBA
PNGs. Each of the ten silent H.264/yuv420p MP4s had 240 consecutive 50 ms display
timestamps. The held views start at 0, 4.10 and 7.40 seconds. The rotation from
the last frame to the first measured 0.030 degrees against a largest per-frame
turn of 0.935 degrees. The animated images decoded to a 12-second indefinite loop.
The WebP encoder coalesced repeated samples and retained their delays. The tour
WebPs and posters retained partial edge alpha, and the GIFs and MP4s used a white
matte. All 58 assets fit the 20 MiB requirement. The largest was the Douge GIF
at 16.559 MiB.

Visual review sampled opening views, holds, turns and the seam from all nine MP4s.
Silhouettes fit through the sampled turns, including PM2 spikes and STIV turrets.
The transparent posters composited cleanly on light and dark backgrounds. At
960 &times; 540, the comparison's twofold frame had readable names, lattice labels
and walks. Sampled cues advanced with all nine coats and returned to the fivefold
hold across the seam.

## Publication and controls

Node 26.15.1 executed the actual scripts published in `output/showcase/index.html`
and `output/showcase/capsids.html` with mocked DOM and media elements. All local
media URLs resolved to nonempty files. The combined page had 21 cards and 148 local
media references to 85 files. The offline capsid page had nine cards and 64 references
to 37 files. The [capsid category](../../docs/animations/CAPSIDS.md) had 41 media
references to 21 files, covering nine tours, the synchronized comparison, their
stills and the handedness figure. Its 20 local document and builder links also
resolved to files, and all five heading fragments matched the destination headings.

Both pages passed checks for lattice filters, modal transitions, play and pause,
reduced motion, the synchronized comparison link and symmetry seeks at 0.8, 4.9
and 8.2 seconds. The combined page also passed group and hash navigation. The mocked
media checks covered a stalled lead, delayed startup, current and stale play
rejections, hidden cards, hold boundaries and the loop seam. A fixture with different
hold times verified that the controls use the published schedule. Live browser and
Impress playback remain unverified.

## Fresh-process replay

The isolated replay fetched ten fresh mmCIF deposits from RCSB. Nine fed the tour
builders and 1SVA supplied the static SV40 plate input. The other 30 inventory
entries referenced preserved originals. The replay verified accession headers and
recorded revision dates and SHA-256 fingerprints for the ten fresh files.

Nine separate Python processes generated all 2,160 camera settings from the shared
catalog and tour schedule. The checks covered chain selections, proper rotations,
fixed pivots and scale, depth, the three 32-frame holds and the loop closure.
The native raster and encode replay completed all 240 frames of `T01_STMV_1A34`
and decoded its MP4, GIF, WebP and poster. The other eight tours replayed frames
000, 057, 082, 148 and 239. Those samples retained their production pose numbers
and used a common crop per coat. This run used illustrate 26.12.0, Python 3.12.16,
FFmpeg 9.1 and Pillow 13.0.0.

A separate rebuild used the completed tour frames to assemble a new comparison.
The 1920 &times; 1080 H.264/yuv420p video decoded through all 240 frames at 20 fps.
The cue states were checked across the timeline. Visual review at 864 px covered
holds, turns and the seam. The three native plates and the walk figure also
regenerated with the fresh deposits and completed tour records. At 864 px, the
axis and handedness markers aligned, the two same-scale trimer overlays were clear,
and the nine walks ran left to right over visible coat sites.

## Repeat the checks

Use a separate checkout for an isolated replay and set `illustrate` to the absolute
path of the native executable. Use the build commands in
[CAPSIDS.md](CAPSIDS.md#build-the-comparison) for the full comparison. For a smaller
replay, download the originals and run the individual STMV builder.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m builders.build_stmv --illustrate "$illustrate"
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=codec_name,pix_fmt,r_frame_rate,duration,nb_read_frames \
  output/showcase/capsids/T01_STMV_1A34.mp4
ffmpeg -v error -xerror -i output/showcase/capsids/T01_STMV_1A34.mp4 -f null -
```

Use `output/showcase/<PDB>/render.json` to identify the inputs, native binary,
whole-tour crop and hold frames. Read the matching settings and native crop bounds
in `scenes/` and the normalized PNGs in `frames/`. For a coordinate handoff check,
import those originals with Rust's `load_structure` and apply `prepare_scene` to
the saved settings. Compare the prepared source IDs, copy IDs and projections with
an independent parse of the mmCIF sites and affine operations. Regenerate the plates
with the commands in [README.md](../../docs/figures/capsid_plates/README.md).

Record the versions, deposit revision dates and SHA-256 fingerprints for the run
and review structural assumptions affected by any revised deposit. Inspect the
holds, turns and seam at teaching size and decode the new media. Assess the new
run against the intended structure, framing and timing, and check browser and
Impress playback separately when those targets are used.
