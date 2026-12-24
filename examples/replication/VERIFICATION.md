# Replication verification record

This record captures local verification completed on 2026-12-23 for seven bacterial chapters and
one human Top1 comparison. It separates authored teaching claims, deposited-protein coordinates,
visual review, media decoding, film-cut placement, and sampled fresh-process reproduction.

## Scope and rebuild

[STRUCTURES.md](STRUCTURES.md) records the bacterial selections, omissions, and construct limits.
[TYPE_IB.md](TYPE_IB.md) records the human Top1 selection and its teaching limit. Deposited
proteins provide fixed source poses. The DNA and RNA drawings, protein arrivals, gate motion,
strand changes, and time spacing are authored teaching staging, not measured molecular
trajectories or rates.

The tracked build ran from the checkout root after downloading the recorded inputs.

```bash
bash examples/showcase/download_inputs.sh
illustrate=../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 -m examples.replication.render --illustrate "$illustrate"
```

The runner started each of the eight builders in a separate Python process and assembled the seven
bacterial chapters into a 112-second film. After the full series was built, the fork, its README
preview, and the chaptered film were rebuilt. Four faint right-end polarity labels extended past
the view during the fork zoom. The repair fades labels by their projected margin. Fresh frame
matches, counts, and film-cut checks were reconfirmed after that rebuild. The render records retain
input and renderer hashes. This local run used macOS 27.3, Python 3.12.16, Pillow 13.0.0,
Biopython 1.88, numpy 2.5.5, rsvg-convert 2.63.5, ffmpeg 9.1, and illustrate 26.12.0. These are
run observations, not pins.

## Teaching stages

The fork keeps paired DNA for 51 samples through 2.5 seconds. Its 182-unit rest pitch,
121.84255-unit compressed pitch, 123.35556- and 58.64444-unit visible grooves, and return to
182 units are illustrative screen geometry. They do not measure a deposited duplex or model an
origin mechanism.

Gyrase and Topo IV use the same type IIA gate drawing with staggered cuts four base-pair pitches
apart. Across 161 local samples, all 52 base stubs remain. At local 2.1 seconds, 26 rungs still
connect across the DNA and each cut backbone has a 26-unit gap. At 4.3 seconds, four central
pairings disengage, leaving 22 rungs while the intact T duplex passes with 31 units of central
clearance on each side. By local 7.1 seconds, all 26 rungs are restored.

The fork overview holds exactly at chapter time 8 seconds, then changes to the cutaway immediately
afterward. The suggested pause points are chapter times 10.1, 12.3, and 15.1 seconds. The Topo IV
panel maps the same gate stages into its chapter, with duplex passage at 9 seconds and resealing at
10.8 seconds. Gyrase acts on a segment of the same DNA molecule ahead of the fork. Topo IV acts
on the other daughter duplex at a crossing. These are schematic teaching events, not molecular
kinetics.

The Top1 comparison shows one teal-strand nick beginning at 3.5 seconds. The controlled swivel
runs from 6.2 through 11.6 seconds, and the teal backbone reseals at 13.6 seconds. All 360
samples retain 45 rungs. An explicit MP4 check sampled the color of a 5-by-5 region at the Top1
break and the opposite strand in the 340 frames before replay. Only the 3.5 to just before
13.6-second interval shows the gap, blue remains continuous at the site, and every sample has the
same single-nick order. The corresponding fork check also confirms that both gyrase-site colors
return after the gate closes. The drawing changes from four to three turns, with a free-end range
of 212 to 404 screen units and a largest adjacent vertical step of 5.5 units. The 1A31 pose
provides a covalent cleavage-state comparison, not a measured swivel pathway or rate.

## Coordinate evidence

Fourteen original mmCIF identifiers supply 69 native pose files, including repeated poses used in
more than one chapter. The complete render contains 61,036 visible C-alpha circle centers.
Independent projection checks, including hidden circles retained with `--keep-hidden`, match
127,378 selected C-alpha positions with maximum per-axis error of 0.0005001 SVG unit or less.
Every camera determinant is positive and differs from +1 by at most 4e-16. These checks establish
the projected coordinates of the stated protein selections. They do not validate the drawn DNA or
an atomistic mechanism between source poses.

For Top1, [TYPE_IB.md](TYPE_IB.md#coordinate-handoff) maps the duplex axis from paired C1&#8242;
midpoints and anchors the screen pivot at the PTR723 phosphorus. Its projected paired-midpoint
offset is 47.65 screen units vertically, represented by the 48-unit vertical offset in the drawing.
The protein-only pose omits deposited DNA and PTR phosphorus, so this mapping locates the authored
nick and swivel without asserting their visibility in the protein rendering.

## Visual and encoded media

All eight 1280 by 640 loops render at 20 fps. They contain 2,600 transparent PNG frames, 1,300
SVG animation samples, and 22 editable stills. All eight full-size posters retain transparent
pixels, and their alpha channels exactly match their selected source frames. Visual review at
delivery and reduced preview sizes checked protein poses, backbone breaks, passage cues, labels,
and final states. That is visual acceptance evidence, not independent scientific validation.

The measured full-size loops follow. `loop` records the encoded loop flag. A value of `0` is stored
for every GIF and WebP loop. WebP retains alpha and GIF does not.

| Chapter | Duration | WebP frames, loop, alpha | GIF frames, loop, alpha |
| --- | --- | --- | --- |
| Origin | 18 s | 332, 0, yes | 360, 0, no |
| Fork | 22 s | 347, 0, yes | 440, 0, no |
| Priming | 14 s | 164, 0, yes | 280, 0, no |
| Leading | 14 s | 180, 0, yes | 280, 0, no |
| Lagging | 14 s | 244, 0, yes | 280, 0, no |
| Maturation | 14 s | 216, 0, yes | 280, 0, no |
| Termination | 16 s | 228, 0, yes | 320, 0, no |
| Top1 | 18 s | 230, 0, yes | 360, 0, no |

The 896 by 448 README WebP previews decode at the same respective durations and range from 2.88
to 9.22 MiB. Individual slide videos decode as 1280 by 640 H.264 at 20 fps. These are local
decoding, dimensions, timing, loop, and alpha observations.

## Film-cut evidence

The bacterial film has 2,240 H.264 frames, seven seekable chapter starts, and a 112-second
duration. The cut check covers all 14 chapter first and held-completion frames. It compares each
decoded frame to the intended transparent source composited on the film's white matte, then to an
adjacent or opposite reference pose. RGB mean absolute error on the 0 to 255 scale is at most
1.002 for every intended pose and at least 19.74 for every alternative. This proves the sampled
cut placement and held completion against those references.

## Sampled reproduction

A fresh-process rebuild sampled 120 frames across all eight outputs, including every editable pose
and each loop seam. Every sampled rendered RGBA frame exactly matched its source frame. This is
sampled reproduction evidence rather than a claim that every frame will reproduce byte-for-byte in
a new environment.

## Applications

Chromium 159.0.8154.6 with Playwright 1.65.3 verified all eight autonomous SVG animations wrap
from their last index to zero. Across 1,300 samples, 7,134 visible text nodes stayed within the
canvas after the correction. The local README picture markup selected the matching demo or static
poster at 896-pixel and 420-pixel widths in all 32 tested combinations.

Google Chrome 159.0.8154.113 found changing pixels in all eight full-size and README WebPs, GIFs,
standalone MP4s, and the combined film. Static posters did not change. With repeat enabled, the
Top1 MP4 crossed from 17.993 to 0.029 seconds after a seek near its end.

LibreOffice 26.8.4.1 on macOS used its invisible native MacAVF media service with a clean profile.
All nine MP4s reported their expected dimensions and durations, advanced playback position for
every sample by about 1.50 seconds, and decoded distinct 1280 by 640 frames at 0 and 8 seconds.
The plain headless test clock did not advance, so this check used `--invisible` with native event
processing. A temporary isolated Impress presentation closed before a full loop. It does not
establish continuous windowed slideshow playback, and this record makes no such claim.
