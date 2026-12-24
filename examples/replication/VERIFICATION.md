# Replication verification record

This record captures the 2026-12-24 molecular-motion delivery for seven bacterial chapters and
one human Top1 comparison. It keeps teaching interpretation, coordinate fidelity, visual review,
media decoding, application playback, and fresh-process replay as separate observations.

## Scope and provenance

[STRUCTURES.md](STRUCTURES.md) records the bacterial selections, omissions, and construct limits.
[TYPE_IB.md](TYPE_IB.md) records the human Top1 selection and teaching limit. The downloader
verified all 30 original classroom inputs. Eighteen supply this delivery.

Deposited proteins provide the fixed poses and endpoint conformations. Drawn DNA and RNA, arrivals,
departures, gate movement, strand changes, and timing provide authored teaching staging. They make
no claim about a measured molecular trajectory, reaction pathway, or rate.

The canonical native CLI rendered the delivery on macOS 27.3 with Python 3.12.16, NumPy 2.5.5,
Pillow 13.0.0, SciPy 1.18.1, Biopython 1.88, ffmpeg 9.1, and rsvg-convert 2.63.5. These are run
observations. They do not set dependency pins.

The [Rebuild the sequence](README.md#rebuild-the-sequence) section gives the replay commands.

## Teaching stages

The fork keeps paired DNA through 2.5 seconds. Its compressed and restored pitch, visible grooves,
and return to the rest geometry support the opening teaching cue.

The type IIA cutaway shows staggered cuts four base pairs apart, gate opening, intact-duplex
passage, and resealing in that order. The fork overview pauses at eight seconds before the cutaway.
Suggested discussion points occur at 10.1, 12.3, and 15.1 seconds. Gyrase acts ahead of the fork
on one DNA molecule. Topo IV acts where the two daughter duplexes cross.

The Top1 comparison retains all bases, opens the teal-strand nick at 3.5 seconds, shows the
controlled swivel from 6.2 through 11.6 seconds, and reseals the teal backbone at 13.6 seconds.
The 1A31 pose supports a covalent-cleavage-state comparison. The timing and swivel are authored
staging.

## Coordinate evidence

Eighteen source identifiers provide the deposited material for the delivery. Five registered
endpoint pairs support teaching interpolation.

- `6QEL` to `6QEM` for DnaB-DnaC
- `4MZ9` to `1EYG` for SSB
- `8VAL` to `8VAQ` for the clamp loader
- `5FKU` to `5FKV` for Pol III
- `8OO6` to `8OOY` for Pol I

All 29 endpoint-chain pairs retain matching sequences across 10,189 shared positions. The stored
Pol I coordinates run from `8OO6` to `8OOY`. The displayed closure runs from `8OOY` to `8OO6` and
the opening uses the reverse direction. These interpolated poses support the selected endpoints.

Gyrase, Topo IV, and Top1 use three authored rigid hinges. Readback retained the selected C-alpha
identities, endpoints, fixed groups, rigid distances, and proper camera orientation. We projected
the selected C-alpha positions independently and checked them against the native SVG centers,
including the hidden sites exposed by `--keep-hidden`. The greatest observed per-axis difference
was about 0.0005 SVG units. Every checked camera determinant was +1.

For Top1, [TYPE_IB.md](TYPE_IB.md#coordinate-handoff) maps the duplex axis from paired C1&#8242;
midpoints and places the screen pivot at the PTR723 phosphorus. The protein-only pose omits the
deposited DNA and PTR phosphorus. The mapping locates the authored nick and swivel for the drawing.

## Visual and media evidence

The delivery includes silent 1280 by 640 H.264 chapter movies, a 40-second close-up reel, WebP
previews, posters, transparent PNG frames, and editable stills. The close-up reel has eight shots
with endpoint holds and a three-second sweep.

Visual review covered labels, representative stills from every chapter, cap geometry, lagging
fragments at 11.9 seconds, reduced-motion posters, and captions. The SVG review found no recorded
text overflow in its sampled animation groups. This was a Pillow estimate of static SVG text.

The preview samples retained their intended alpha. Encoded-media review found the expected visual
cues in the reviewed frames. The Top1 readback showed the teal gap from 3.5 seconds until 13.6
seconds while the blue backbone remained continuous.

The bacterial film contains seven seekable chapter starts across 112 seconds. Review found the
intended opening and held-completion frames at the chapter cuts.

## Fresh-process replay

A fresh process rebuilt the chapter, companion, and close-up artifacts from the documented inputs
and commands on this machine. The rebuilt delivery retained the usable teaching sequence, event
order and cues, framing, timing, alpha treatment, and chapter cuts reviewed above. This observation
applies to the recorded macOS environment. It leaves clean-install and cross-platform replay open.

## Applications

Native headless macOS AVFoundation checks decoded all ten silent 1280 by 640 movies. Brief muted
AVPlayer checks advanced each movie for about 1.25 seconds. These observations cover decoding and
short advancement.

Browser playback and uninterrupted windowed Impress slideshow playback remain untested for this
delivery. Historical 2026-12-23 browser and invisible Impress observations apply to the earlier
delivery.
