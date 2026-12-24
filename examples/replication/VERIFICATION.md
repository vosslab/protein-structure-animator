# Replication verification record

This record captures the 2026-12-24 molecular-motion delivery for seven bacterial chapters and
one human Top1 comparison. It separates authored teaching staging, coordinate fidelity, visual
review, encoded-media checks, application playback, and same-machine reproduction.

## Scope and rebuild

[STRUCTURES.md](STRUCTURES.md) records the bacterial selections, omissions, and construct limits.
[TYPE_IB.md](TYPE_IB.md) records the human Top1 selection and teaching limit. The downloader
verified all 30 original classroom inputs. Eighteen are used by this delivery.

Deposited proteins provide fixed poses and endpoint conformations. DNA and RNA, arrivals,
departures, gate motion, strand changes, and timing are authored teaching staging. They do not
measure molecular trajectories, reaction pathways, or rates. The canonical native CLI rendered
the delivery on macOS 27.3 with Python 3.12.16, NumPy 2.5.5, Pillow 13.0.0, SciPy 1.18.1,
Biopython 1.88, ffmpeg 9.1, and rsvg-convert 2.63.5. These are run observations, not dependency
pins.

The [Rebuild the sequence](README.md#rebuild-the-sequence) section gives the exact replay commands.

## Teaching stages

The fork retains paired DNA through 2.5 seconds. Its 182-unit rest pitch, 121.84255-unit
compressed pitch, visible grooves, and return to 182 units are illustrative screen geometry.
They do not measure a deposited duplex or model an origin mechanism.

Gyrase and Topo IV use the same type IIA gate drawing with staggered cuts four base-pair pitches
apart. All 52 base stubs remain in each of 161 gate samples. At 2.1 seconds, 26 rungs connect
across the DNA and each cut backbone has a 26-unit gap. At 4.3 seconds, four central pairings
disengage, leaving 22 rungs, while the intact T duplex passes with 31 units of central clearance
on each side. All 26 rungs return by 7.1 seconds. These times are local to the cutaway.

The fork overview holds at chapter time 8 seconds before the cutaway. Suggested pause points are
10.1, 12.3, and 15.1 seconds. Topo IV places duplex passage at 9 seconds and resealing at 10.8
seconds. Gyrase acts on a segment of the same DNA molecule ahead of the fork. Topo IV acts on the
other daughter duplex at a crossing. These are schematic teaching events, not molecular kinetics.

The Top1 comparison opens one teal-strand nick at 3.5 seconds, stages a controlled swivel from
6.2 through 11.6 seconds, and reseals the teal backbone at 13.6 seconds. It retains 45 rungs.
The 1A31 pose gives a covalent-cleavage-state comparison. It does not measure a swivel pathway or
rate.

## Coordinate evidence

Eighteen source identifiers provide the deposited material for the delivery. Five endpoint pairs
use registered teaching interpolations. All 29 endpoint-chain pairs have zero sequence differences
across 10,189 shared positions. They are 6QEL to 6QEM for DnaB-DnaC, 4MZ9 to 1EYG for SSB, 8VAL
to 8VAQ for the clamp loader, 5FKU to 5FKV for Pol III, and 8OO6 to 8OOY for Pol I. The Pol I
coordinates are stored as 8OO6 to 8OOY. The displayed closure runs 8OOY to 8OO6, with the reverse
direction used for opening. These intermediates are not observed paths or kinetics.

Gyrase, Topo IV, and Top1 use three authored rigid hinges. Readback checks the derived C-alpha
identities, endpoints, rigid distances, fixed groups, short contacts, and proper rotation
determinants. Hinge endpoint and fixed-group errors are zero. The greatest rigid-distance error is
0.0000014 A. Independent projection of 482 native chapter SVGs examined 665,427 selected C-alpha
positions, including repeats, with 309,233 visible. Projection of 488 close-up SVGs examined
840,946 selected positions with 379,441 visible. Center checks included hidden atoms through
`--keep-hidden` and visible atoms. The maximum per-axis error was 0.0005001 units and every camera
determinant was +1.

For Top1, [TYPE_IB.md](TYPE_IB.md#coordinate-handoff) maps the duplex axis from paired C1&#8242;
midpoints and places the screen pivot at the PTR723 phosphorus. The protein-only pose omits the
deposited DNA and PTR phosphorus. The mapping locates the authored nick and swivel without
claiming their visibility in the protein drawing. These checks support coordinate fidelity for the
named protein selections and derived motions. They do not validate the drawn nucleic acids or an
atomistic mechanism between poses.

## Visual and encoded media

The eight chapter movies are silent 1280 by 640 H.264 files. The close-up reel has 800 frames in
eight shots. Each shot uses 61 distinct protein-half images, a one-second hold at each endpoint,
and a three-second sweep. Its WebP preview is 896 by 448, runs 40 seconds, and has a poster.
The chapters contain 2,600 transparent PNG frames and 26 editable stills.

Visual review covered labels, representative stills from every chapter, corrected cap geometry,
unoccluded lagging fragments at 11.9 seconds, and reduced-motion posters. Static SVG text ink
estimates found no overflow in 1,300 animation groups. This is a Pillow approximation, not browser
SVG layout testing.

Every 100-millisecond sample of the nine README WebP previews was compared with its selected and
resized production PNG. All 1,700 decoded alpha planes matched exactly. The greatest white-matted
RGB mean absolute error on a five-pixel grid was 1.207 on the 0 to 255 scale.

ffmpeg compared a rotating 4-by-4 grid on every one of 5,640 frames across all ten MP4 files to
their white-matted sources. The greatest frame mean absolute error was below 1.424 on the 0 to 255
scale. This is encoded-media fidelity evidence, not independent scientific validation.

The Top1 MP4 readback found the teal gap only in the [3.5, 13.6) interval across 340 pre-replay
samples. It produced 202 gap frames and retained a continuous blue backbone.

## Film-cut evidence

The bacterial film has 2,240 H.264 frames, seven seekable chapter starts, and a 112-second
duration. All 14 chapter first and held-completion frames matched their intended white-matted
source with RGB mean absolute error at most 1.0016 on the 0 to 255 scale. An adjacent or opposite
reference had error at least 19.7786. This verifies the checked cuts and held completions.

## Same-machine reproduction

A fresh process reproduced all 3,964 chapter and companion artifacts with identical SHA-256
checksums. It also reproduced all 2,266 close-up artifacts with identical checksums. That set
contains 800 PNG files, 488 each of native CIF, JSON, and SVG files, `chapters.ffmeta`, and
`render.json`. The bacterial film and close-up reel were compared separately and each had the same
SHA-256 checksum as its respective rebuild. These checks establish byte identity on the same
machine. They do not establish reproduction on a different machine or software stack.

## Applications

Native headless macOS AVFoundation checks passed for all ten silent 1280 by 640 movies. The 8% and
58% thumbnails were distinct. Brief muted AVPlayer checks advanced by 1.250 to 1.269 seconds.
These checks establish decoding and short advancement. They do not establish full playback.

Browser playback and windowed Impress slideshow playback remain untested for this delivery.
Historical 2026-12-23 browser and invisible Impress observations apply to the earlier delivery and
do not verify the current files.
