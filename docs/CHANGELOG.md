# Changelog

## 2026-12-24

### Additions and New Features

- Add ten runnable molecular motion studies from seven MolMovDB catalogue leads and three newer
  structural studies. Register local RCSB deposits with shared landmark fitting, fixed overview
  and inset cameras, and projected annotations. Record selections, measurements and input hashes.
  Four studies illustrate an endpoint interpolation and six cut between experimental poses.
  [STRUCTURES.md](../examples/molecular_motions/STRUCTURES.md)
- Deliver 15-second prediction-and-answer loops with transparent WebP previews and reduced-motion
  posters. Build a seekable 150-second MP4 that holds each final explanation in place of the
  standalone loop's return to the question. Add the ten studies as a fifth gallery alongside
  the existing 35 loops. [MOTIONS.md](animations/MOTIONS.md)
- Illustrate native uracil excision in a standalone SVG and pair it with the Top1 backbone nick
  lesson. The UDG study shows the deposited analog and product poses.
  [uracil_excision.svg](figures/uracil_excision.svg)
- Feature ten looping highlights in the [README](../README.md#animation-highlights), including
  bacterial gyrase at the fork alongside human Top1. Group 35 loops in the galleries for
  [DNA replication](animations/REPLICATION.md),
  [virus capsids](animations/CAPSIDS.md), [molecular structures](animations/STRUCTURES.md) and
  [molecular machines](animations/MACHINES.md). Reuse the published loops and reduced-motion stills.
- Add native Goodsell capsid tours for T = 1, 3, 4, 7, 9 and 13. Color coat positions across
  the 60 repeats and trace a fivefold, twofold, threefold, fivefold camera loop around each
  fixed shell. Record sources and selections in
  [CAPSIDS.md](../examples/showcase/CAPSIDS.md).
- Add PM2 (2W0C), Sputnik (3J26) and STIV (3J31) to show trimeric coats at pseudo-T = 21,
  27 and 31. Derive T and lattice class from the `(h, k)` steps independently of the palette.
- Show all nine capsid WebP previews and stills in the
  [capsid gallery](animations/CAPSIDS.md). Synchronize the nine capsid tours in the 21-structure
  local gallery, with lattice-class and symmetry-view controls. Deliver a labeled comparison MP4
  for classroom slides.
- Add [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md) with virus records, an ideal-lattice lookup
  through T = 100, and an illustrated comparison of straight, equal-step and skew lattices.
- Add seven native scenes and three editable SVG overlays for the CCMV symmetry-axis plate,
  the HK97 versus SV40 handedness plate and the same-scale Sputnik versus STIV trimer plate.
  Document optional capture commands in
  [capsid_plates/README.md](figures/capsid_plates/README.md).
- Register nine `(h, k)` lattice walks on their tours' held twofold views using chain centroids
  from the deposited assemblies. Place rice dwarf virus stops at junctions of P8 trimers.
  [walks.json](figures/capsid_plates/walks.json)
- Add SV40 (1SVA) as a plate-only structure in the 40-input showcase manifest.
  [inputs.txt](../examples/showcase/inputs.txt)
- Limit individual capsid animated WebP and GIF downloads to 420 pixels on the longer side.
  Keep MP4s and posters at rendered size.
- Add five paired C-alpha endpoint motions for SSB (4MZ9 to 1EYG), clamp loader
  (8VAL to 8VAQ), DnaB-DnaC (6QEL to 6QEM), Pol III (5FKU to 5FKV), and Pol I
  (8OO6 to 8OOY).
- Add three explicitly authored rigid-hinge demonstrations for gyrase (6RKS), Topo IV
  (4I3H), and human Top1 (1A31). Keep their gates and cap motions as teaching staging,
  not measured trajectories or kinetics.
- Add shared first-model polymer C-alpha selection, correspondence, proper registration,
  constrained intermediates, derived mmCIF handoffs, and recorded motion provenance. Add
  SciPy support for the coordinate-motion transforms.
- Add an optional 40-second replication close-up reel builder that writes a chaptered 1280 by 640
  H.264 MP4. Capture a transparent 896 by 448 WebP preview and reduced-motion poster for
  [the replication README](../examples/replication/README.md#watch-the-proteins-move).
- Add [MOLMOVDB.md](tools/MOLMOVDB.md) with working catalogue links, the Taq polymerase
  residue numbering issue and a guide to the GroEL coordinate archive.
- Rank ten proposed protein animations for BIOL 301 and biochemistry in [ROADMAP.md](ROADMAP.md).
- Add shared animation authoring tools for selecting a structural feature, aiming at its
  centroid, sampling turns and return paths, and revealing a focus layer with native alpha.
  Document runnable recipes for molecular views, capsid tours and staged mechanisms in
  [ANIMATION_BUILDERS.md](tools/ANIMATION_BUILDERS.md).
- Share capsid camera holds, eased turns, comparison cues and gallery seek times through
  [tour.py](../protein_animator/tour.py). Share chapter frame schedules, MP4 chapter metadata and
  seek keyframes between the bacterial film and the close-up reel.
- Pair the five-second transparent GroEL view with a sampled 384 x 384 WebP and still of the
  20-second gold-and-blue course turn on white. The course build delivers 500 frames at 25 fps.
  [MACHINES.md](animations/MACHINES.md)

### Behavior or Interface Changes

- Move published animation loops and their posters to `docs/animations/`, with the capsid gallery
  pairs under `docs/animations/capsids/`. File standalone figures under `docs/figures/` and keep
  application captures under `docs/screenshots/`. Update the embeds and preview capture paths.
- Name each capsid delivery and gallery download by its derived triangulation number, short name
  and PDB ID, such as `T07_HK97_1OHG` or `pT31_STIV_3J31`. Use the encoder's named output stem to
  deliver the MP4, WebP, GIF and poster in `output/showcase/capsids/`. Keep raw frames, native
  scenes and render records in the original PDB ID directories.
- Use a PDB accession inventory for the showcase. Both download commands preserve local mmCIF
  originals, retrieve missing deposits and validate identity and coordinates. Builders accept
  revisions that satisfy their structural checks. Keep input hashes for the run that used them.
  [inputs.py](../protein_animator/inputs.py)
- Give each classroom builder a `structures.Clip`. Name clips from the same PDB deposit
  independently so each has its own outputs and download names. Use one
  [molecule catalog](../builders/molecule_catalog.py) for build order, gallery cards and preview
  capture choices. Keep the comparison grid and lattice walks in `COMPARISON` and register
  individual capsid tours in `CAPSIDS`.
- Declare a chapter's description and editable still times alongside its timed scene. Use the same
  SVG metadata and teaching pose across its loop, stills and poster.
- Check required polymer chains, residue positions and components against model 1's selected atom
  rows before rendering. After those checks pass, verify the filtered mmCIF on readback and atomically
  install `selected.cif`.
  Check the original deposit hash again before rendering directly from it. Record the deposit
  and renderer input hashes. [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md#data-flow-through-trypsin)
- Stop for review if the classroom selection contains alternate conformers, or if a direct
  clip would render zero-occupancy atoms. Filtered clips continue to omit zero-occupancy rows.
  [structures.py](../protein_animator/structures.py)

### Fixes and Maintenance

- Reuse `Shell.copy_centers` and the comparison builder's completed-tour checks when adding
  lattice walks to held frames.
- Require 60 distinct deposited assembly transforms for each capsid tour. Verify the local
  deposit hash from selection through native rendering and when adding lattice walks to a
  completed tour. [capsid_shell.py](../protein_animator/capsid_shell.py)
- Invalidate the render completion record before rebuilding a tour, and reuse repeated poses
  during native rendering and comparison compositing.
- In the local capsid galleries, realign visible tours at shared symmetry holds and correct
  clips that resume late during a hold. Pause the group if a playback request fails.
  [index.html](../examples/showcase/index.html)
- Record structural sources, construct limits, and omissions for the new motion examples.
  Clarify teaching cues for loading, primer and strand-end use, clamp closure, nick sealing,
  gate passage, the Top1 nick-and-swivel comparison, and the released Okazaki-fragment still
  after polymerase departure.
- Guard the larger, fixed Top1 native viewport so its cap motion remains within its intended
  projection while other replication poses keep their existing framing.
- Derive the ATP motor's right-handed basis from the c-ring, F1 head and subunit a. Check the
  assembly's chain groups and geometry and require preparation again when the input changes.
  [render_oxillustrate.py](../examples/atp_synthase_motor/render_oxillustrate.py)
- Keep the native gallery scene defaults in the view renderer. Share C-alpha atom rules between
  capsid coats and replication poses, preserving label and author chain namespaces.
- Include custom sphere radii from all base and reveal views when calculating fixed framing.
  [views.py](../protein_animator/views.py)
- Share GroEL's expanded model 1 assembly check and fixed-canvas rendering between its
  five-second and course turns. When downloading or building with anonymous 1OEL and 8DBU
  assemblies, verify the remapped polymer entity and original author chain pairs against their
  accessioned companions. [inputs.py](../protein_animator/inputs.py)
- Invalidate completion records before replacing outputs, prune surplus numbered files and
  publish the new record atomically after delivery. Validate the numbered PNG sequence
  before encoding the course GroEL turn. [delivery.py](../protein_animator/delivery.py)
- Withdraw the ATP frame receipt when replacing preparation or rendered frames. Record the
  completed request's `rendered_indices` so a sampled render identifies its own frames.
  [render_oxillustrate.py](../examples/atp_synthase_motor/render_oxillustrate.py)
- Keep published alpha preview pairs when local ATP, GroEL or Mol* hexokinase sources lack a
  complete five-second render record and its full PNG sequence.
  [capture_readme_visuals.py](../devel/capture_readme_visuals.py)
- Accept expanded frame suffixes such as `frame_1000.png` while requiring the exact sequence
  for the requested frame count. [encode_loop.py](../tools/encode_loop.py)

### Developer Tests and Notes

- Cover registration with matched anchors in a different order from the source file. Check
  the transformed full molecule and RMSD of the paired anchors.
  [test_motion_geometry.py](../tests/test_motion_geometry.py)
- Record molecular motion checks for coordinates, presentation, playback and reproduction.
  [VERIFICATION.md](../examples/molecular_motions/VERIFICATION.md)
- Cover a displaced assembly center and the Class I and III lattices that share T = 49.
  [test_capsid_shell.py](../tests/test_capsid_shell.py)
- Check that scaled WebP and GIF loops retain motion and their respective transparency and white
  matte. Verify scaled loop dimensions and native poster and MP4 dimensions with real codecs.
  [e2e_encode_alpha.py](../tests/e2e/e2e_encode_alpha.py)
- Exercise the encoder's default and named destinations with the codec check. Cover recovery of
  the right-handed ATP basis from a translated and rotated motor geometry.
  [e2e_encode_alpha.py](../tests/e2e/e2e_encode_alpha.py)
  [test_atp_synthase_geometry.py](../tests/test_atp_synthase_geometry.py)
- Add regression coverage for C-alpha identity matching, handed registration, constrained
  intermediate geometry, rigid hinge ranges, replication motion order, Top1 semantics, and
  fixed native viewport bounds.
- Check the rebuilt lesson for the order of events. In the Top1 clip, the teal strand breaks before
  it swivels, while the blue backbone stays intact.
- Remove the close-up builder's unused output checksums. The render record still identifies each
  source and links protein poses to frames.
- Record that animation review uses informed LLM judgment. Provide before-and-after comparisons on
  request.
- Add regression checks for tour holds, cues and closure, swapped anonymous assemblies
  and interrupted replication rendering.
- Cover preservation of completed trypsin outputs after a model 1 teaching-site check fails.
  Check that long frame sequences accept their expanded suffixes and reject gaps and extras.
  [test_structures.py](../tests/test_structures.py) and [test_encode_loop.py](../tests/test_encode_loop.py)
- Sample native rasters from all twelve molecular recipes and complete a GFP render and encode.
  Re-encode both chaptered films from completed frames and verify chapter starts, joins and decoding.
- Verify the nine capsid tours, comparison and offline gallery controls. Replay all nine
  camera plans, the full STMV raster and encode, and sampled native frames of the other
  eight. The control tests use mocked media elements. Live browser and Impress playback
  remain unverified. [CAPSID_VERIFICATION.md](../examples/showcase/CAPSID_VERIFICATION.md)

## 2026-12-23

### Additions and New Features

- Add seven connected, protein-centered bacterial DNA replication chapters for origin opening,
  fork opening, priming, leading synthesis, lagging synthesis, maturation and termination. Use a
  shared 1280 by 640 canvas, named native protein-pose registry, shared DNA and RNA drawing
  primitives, individual builders and a 112-second chaptered film. Native Rust SVG supplies the
  protein poses while the builders author the substrate drawings and teaching staging.
- Add [replication teaching notes](../examples/replication/README.md) and a structural record for
  the five new chapters. Keep deposited protein geometry, authored substrate drawings and staged
  motion distinct.
- Share the type IIA gate between *E. coli* gyrase and Topo IV. It makes one cut in each backbone
  with a four-base stagger, retains fragment-carried bases, passes an intact duplex through the
  gate and reseals before showing twist relief. Rerender the fork as a 22-second chapter within
  the 112-second bacterial film and map the gate into termination's shorter local time. Add a
  separate 18-second human Top1 type IB comparison from 1A31 that retains every base, shows the
  break before the controlled swivel and then reseals.
- Show how two helicases load at the [replication origin](../examples/replication_origin/README.md).
  Pair a close-up of the DnaB-DnaC complex with a diagram of strand entry.
  Follow helicase into the fork and reveal the DNA inside gyrase after it docks.
  Share pose selection, frame export and preview timing between the two builders.
  Add the 18-second loop and a reduced-motion still to the README.
- Open a bacterial replication fork with schematic DNA, DnaB helicase and a gyrase core.
  Use native Rust SVG poses for a standalone vector loop, an editable still and slide media.
  Add the [animation](animations/REPLICATION.md#opening-a-dna-replication-fork) and reduced-motion
  preview to the README.
- Show twelve classroom loops with reduced-motion stills and builder links in the README.
  Add a filterable local gallery and a side-by-side comparison of two assemblies.
- Highlight paired bases and disulfides. Fade proteins to reveal heme, the center
  of GFP and a subunit interface.
- Give each structure a builder. Share framing, coloring, compositing and validation in
  `protein_animator`. Keep the encoder standalone and let callers set frame count and rate.

### Fixes and Maintenance

- Record cache-visible validation guidance. Use pyflakes and relevant tests, keep `__pycache__`
  visible to Git, avoid `py_compile` and `compileall`, and assign each independent task to a
  fresh subagent.
- Anchor primase, polymerases, clamp and ligase to the same primer or nick coordinates used by the
  strand drawings. Correct premature primer appearance, reversed growth arrows and protein-label
  collisions found in first visual pilots.
- Reject editable-still names that would overwrite native pose SVG files. Reuse the selected still
  for the vector fallback, full-size poster and reduced-motion README preview.
- Build the chaptered replication MP4 from PNG frames and hold each completed state at a chapter
  boundary. This avoids replaying the previous chapter's opener before the next teaching event.
- Offset the DNA backbones to show wide major and narrow minor grooves. Label
  both in the opening shot and export that view as an editable SVG.
- Keep the visible duplex paired until helicase arrives. Show the topoisomerase cutaway completing
  duplex passage and resealing before the turns spread out. Update the
  [teaching notes](../examples/replication_fork/README.md#how-the-enzymes-cooperate)
  and both README previews.
- Use projected camera margins to keep the faint right polarity label from clipping during the
  fork pan.
- Use the main Rust `illustrate` command for SVG export and keep both editable enzyme
  drawings. All classroom builders now take the same `--illustrate` argument.
- Rebuild the twelve gallery loops with the renderer's vector shading and hierarchical
  outlines. Refresh the README loops, reduced-motion stills and gallery illustrations.
- Encode full-size WebP loops and posters at quality 95. Use quality 90 in the README
  helper, reducing the thirteen new loops from 20.67 to 17.56 MiB combined.
  Save posters directly with Pillow, removing the capture helper's separate
  `cwebp` dependency.
- Simplify the real-codec check to two frames. Check that motion clears the old
  position, WebP retains transparency and MP4 and GIF have white backgrounds.
  Remove full-frame comparisons and codec-specific color tolerances.
- Refresh the README images without rewriting captions. Sample hemoglobin's 15-second
  turn at 10 fps to stay under 20 MiB. On shorter rebuilds, remove surplus frames and
  scenes from the previous render before encoding.
- Preserve the research report's imported citation IDs in Markdown comments and use
  ASCII degree references so the report passes the repository character check.
- Check the classroom input and renderer hashes around frame rendering. A renderer rebuild
  during encoding could otherwise put the wrong executable hash in `render.json`.
- Document the builders and library with a trypsin quick start, setup guide, file map
  and input-to-media walkthrough. Add a labeled overview and a gallery screenshot.
  Clarify the two downloaders and verify both local galleries in Chrome. Record the
  Impress check and recommend one classroom MP4 per slide.
- Complete the switch to type-aware Oxlint with `oxlint-tsgolint` and one TypeScript compiler.
  Remove obsolete configuration, dependencies, cache cleanup and lint audits. Move the Mol*
  browser globals and CLI logging rules into the local Oxlint configuration.
- Refresh the npm lockfile, replace template package metadata and fix the clean script path.
  The dependency update, audit, clean install and codebase checks pass.
- Synchronized shared style guides, tests, and repository support files from the starter template.

### Developer Tests and Notes

- Record [replication verification](../examples/replication/VERIFICATION.md) separately for the
  seven bacterial chapters and human Top1 comparison. Tests check the timing and order of the
  type IIA cuts, passage and resealing, as well as the Top1 nick, controlled swivel and resealing.
- Verify SVG, WebP, GIF and MP4 playback in Chromium and Chrome. The invisible native LibreOffice
  media service plays all nine MP4s. This does not claim continuous windowed Impress slideshow
  playback.

### Decisions and Failures

- The earlier 14-second fork version measured 24.7 MiB with lossless color and 17.8 MiB at
  quality 95 at 1280 x 640 and 20 fps. The revised local 22-second full-size quality-95 WebP
  measures 23.68 MiB and the current quality-90 README preview measures 9.22 MiB.
- In the replication fork, a crossfade made the first and last captions overlap.
  Fade through transparency for replay. Keep SVG gradients outside the moving protein
  groups to reduce redraw work in Firefox. Delay the direction arrow until it fits.

## 2026-12-22

### Additions and New Features

- Add a portable `examples.groel_rotation.biochem` recipe for the two-tone course GroEL turn.
  Reuse the deposited-assembly checks, canonical scene, fixed framing and crop restoration; render
  500 native frames at 25 fps (20 seconds) and validate them before encoding an opaque WebP at
  quality 82. The measured animation is 22,911,008 bytes, down from 76,006,976 bytes with lossless
  encoding. Record the reproducible command and observed output in the slide-builder's GroEL
  motion notes.

## 2026-11-12

### Additions and New Features

- Implement the approved 8DBU ATP synthase motor, native transparent sources and tighter three-loop
  gallery. Preserve complete coordinates, explicit stationary cutaway identities, construct notes
  and authored-motion/frozen-head clash limits. Render 125 corrected native ATP frames with a fixed
  camera, membrane and sparse labels; deliver alpha WebP/poster and white MP4/GIF. Add separate
  GroEL/Mol* alpha sources, retaining all 437 historical files. Capture three five-second gallery
  loops with one whole-motion crop per protein, exact source alpha and reduced-motion posters.
  Record completed rendering, science and capture evidence in
  [atp_synthase_alpha.md](active_plans/workstreams/atp_synthase_alpha.md). Actual browser/Impress
  playback and local fresh-process replay pass; fresh ordered specification, independent quality
  and integration reviews pass and the manager accepts the completed outcome.

- Add a README animation gallery with continuous five-second Rust GroEL and Mol* hexokinase
  WebP previews, fixed widescreen and phone-style portrait canvases, and matching reduced-motion
  posters. Follow the loops with three static 3N0G appearance options. Reuse verified PNGs without
  changing molecular inputs or full-quality deliveries; preserve earlier README assets for their
  historical reports. Record capture and completed independent checks in
  [animation_gallery_capture.md](active_plans/reports/animation_gallery_capture.md).

- Adopt sibling goodsell-oxillustrate-rs as the canonical Goodsell renderer and visual gold
  standard, with an initial 3N0G still and complete GroEL rotation scope. Add the native-tool guide,
  approved integration plan and evidence ledger; retain historical Mol*/Fortran reports and leave
  existing hexokinase work unchanged. Refresh the static README proof to show native Rust GroEL
  beside the unchanged Mol* hexokinase endpoints, with explicit attribution and the static image
  first. Preserve the hexokinase animated WebP byte-identically. Add native JSON scenes, a small
  GroEL CLI helper and focused geometry checks; retain per-frame scenes and measured dirty-source
  provenance for the external binary.

- Refresh the README as a newcomer landing page with completed-example proof, a verified GroEL
  quick start, scientific limits, and curated tool and evidence routes. Add a five-second, one-play
  hexokinase animated WebP and a static hexokinase/GroEL comparison; record assets, verification, and scoring
  in the visual-refresh report. Encode the README preview directly at quality 90 and retire only
  its superseded managed GIF; full example GIF exports remain available.

### Fixes and Maintenance

- Increase hexokinase Mol* surface opacity to 0.75 so lobe closure is clearer. Keep true-alpha
  gallery delivery, fixed camera, coordinates, timing and magenta glucose; retain historical opaque
  files. Glucose becomes increasingly occluded and faint at closure. Record comparison and checks
  in [hexokinase_visibility.md](active_plans/workstreams/hexokinase_visibility.md).

- Close the accepted ATP synthase and alpha WebP plan after the three ordered PASS reviews.
  Archive [atp_synthase_alpha.md](archive/atp_synthase_alpha.md) with `git mv`, update its backlinks
  and ledger, and remove only the temporary gallery check and QA directory after confirming
  durable log/plugin/report copies. Keep the geometry regression and real-codec end-to-end check.
  Preserve the frozen README, six new gallery assets, product helpers and native binary.

- Correct the exploratory ATP camera reflection to a determinant +1 rotation, regenerate all 250
  coordinate handoffs and 125 native scenes, and retain a normal-lane handedness regression check.
  Use current native crop-origin metadata without reversing unconditional trim. Remove the obsolete
  3N0G scene trim key and correct its current CLI dimension claim; retain historical still assets.

- Close the accepted README animation gallery after fresh specification, independent quality and
  integration PASS verdicts. Reconcile historical caption findings with the correction addendum,
  archive [animation_gallery.md](archive/animation_gallery.md), and remove only its two disposable
  Python checks. Preserve the frozen README, helper, previews and all historical media.

- Correct the README gallery's bold Mol* labels, wrapping-row legend and reproduction link labels.
  Two corrected captures preserve every preview byte; fresh GitHub sanitation and desktop/narrow
  caption checks pass, along with 76 focused Python checks, pyflakes and Bandit.

- Close the accepted initial oxillustrate integration after fresh specification, independent quality
  and integration PASS verdicts. Reconcile the ledger, clarify the GroEL protein-atom count and
  archive [oxillustrate_integration.md](archive/oxillustrate_integration.md); preserve historical
  reports and their separate evidence limits.

- Let `TemporaryDirectory` choose the OS temporary location in the README capture helper; its
  focused Bandit check passes and two captures preserve the source, assets, and README hashes.

- Refresh Prettier to current 3.10.1 with an open-ended `>=3.10.1` minimum after a fresh
  registry check. Formatting passes without source changes.

### Developer Tests and Notes

- Hexokinase visibility checks pass exact imported coordinates/identities, unchanged fixed camera
  and crop, native/gallery alpha, 60-frame five-second infinite looping, and 152 protected hashes.
  Actual Chromium motion continues beyond five seconds on light/dark backgrounds and the matching
  reduced-motion poster stays static. Node syntax, lint, formatting and 96 Markdown-link checks
  pass; full suite and Impress playback are not rerun for this appearance-only change.

- ATP closeout checks pass 108 Markdown-link, README-opening, guidance-format and naming cases.
  Eight closeout documents pass ASCII and whitespace checks; working-tree and cached diff checks
  pass. The frozen README, six gallery assets, native executable and eight replay helpers retain
  their recorded hashes. Only the archived plan and previously staged geometry regression are
  staged. No render, browser capture, full-suite rerun, commit or publication is performed.

- Record independent ATP/GroEL native identity, coordinate and projection PASS evidence, including
  all 3,659,250 selected ATP spheres and zero ATP native projection error. Corrected ATP rendering
  took 36.783 seconds and encoding 14.322 seconds. Native WebP preserves exact alpha, visible RGB
  and light/dark composites; invisible RGB under alpha zero can be normalized. Two gallery captures
  reproduce six new assets and README byte-for-byte; 100 focused gallery checks pass. These results
  do not alone establish playback or reproduction. Separate actual Chromium/Firefox normal and
  reduced-motion checks pass, as does actual Impress ATP MP4 motion with an exact embedded hash;
  exact display pacing and Impress WebP alpha are not claimed. Preserved-input fresh replay
  reproduces scientific handoffs, PNGs, ATP media, six gallery assets, README and capture manifest
  exactly; elapsed fields, logs, generated saved state and independent diagnostics are separately
  classified. Fresh ordered independent reviews pass; the manager accepts the outcome. See
  [atp_synthase_replay.md](active_plans/reports/atp_synthase_replay.md).

- ATP repository checks pass focused geometry, codec, source and JavaScript checks. The broad run
  records 1,164 passed, 1 skipped and 2 failures: unchanged research-report Unicode and an active
  temporary browser probe's naming violation. After owner cleanup, the affected naming gate passes
  five checks. Preserve this separate rerun rather than reporting a green full suite. See
  [atp_synthase_checks.md](active_plans/reports/atp_synthase_checks.md).

- ATP alpha encoder evidence records 125 synthetic real-codec frames with exact decoded WebP and
  poster RGBA, opaque white GIF/MP4 and an unchanged RGB MP4 comparison. Its 641 scoped checks
  pass; these do not establish motor science, accepted rendering, browser/Impress playback or
  fresh native example replay. See [atp_synthase_encoder.md](active_plans/reports/atp_synthase_encoder.md).

- The corrected animation gallery's full Python lane records 1,109 passed, 1 skipped and the
  existing Unicode failure in the research report, whose bytes remain unchanged from HEAD.
  Gallery correction files pass ASCII and whitespace checks; fresh specification, quality and
  integration reviews pass in [animation_gallery.md](active_plans/workstreams/animation_gallery.md).
  These historical counts precede temporary-check cleanup; no new full-suite result is claimed.
  Closeout checks cover 85 focused cases: 84 passed initially, then the one stale archive-link case
  passed after correction. Eight closeout documents pass ASCII; working-tree/cached whitespace
  checks and frozen README/helper/four-asset hashes pass. Only the archived plan is staged; no
  commit or publication was made.

- Verify the native 3N0G still and all 125 GroEL scenes independently for selected atom identities,
  coordinate fidelity, assembly and rotation/framing geometry. Fresh-process replay reproduces
  every PNG, encoded media, poster and still byte-for-byte on this Mac. GroEL replay takes 54.08 s
  and encoding 17.67 s; retain the source/build snapshot and measured limits in
  [oxillustrate_render.md](active_plans/reports/oxillustrate_render.md) and
  [oxillustrate_science.md](active_plans/reports/oxillustrate_science.md). Actual Chromium WebP,
  GIF and MP4 motion, a natural MP4 loop and LibreOffice Impress MP4 slideshow motion pass for the
  new Rust output. Exact Impress pacing and new WebP-in-Impress behavior remain unmeasured. Fresh
  specification, quality and integration reviews passed. The full pytest run recorded 1,031 passed,
  1 skipped and 2 existing failures; the later focused B108 fix passed separately. The unchanged
  research-report Unicode failure remains; no fresh green full-suite result is claimed. Closeout
  checks pass: 78 Markdown-link, README-opening and guidance-format tests, ASCII for seven
  closeout documents, and working-tree/cached whitespace checks. Only the archived plan is staged;
  no commit was made.

- Final specification, quality, and integration reviews passed for the recorded D1/D2 state. The
  integration review checked the dependency/configuration records and evidence boundaries; it did
  not rerun installation, registry checks, the full shell gate, rendering, playback, or the full
  suite.

- Independent README specification review passed at 96/100 for the current WebP state. The reviewer
  inspected both assets and relied on the capture receipt for playback and repeat-capture evidence;
  rendering and browser playback were not rerun. The clean-install score deduction remains. The
  independent README quality review also passed with no actionable defects; one import-order note
  remains nonblocking. It did not rerun rendering, playback, clean installation, Impress, or the
  full suite. The fresh integration review passed with no blockers; it checked content, assets,
  hashes, metadata, score arithmetic, and record consistency, but did not rerun capture, rendering,
  playback, clean installation, or the full suite. Final receipt checks passed: 65 focused Markdown,
  README-opening, and guidance-format tests; ASCII checks for the README, human guidance, changelog,
  and four review/refresh reports; and `git diff --check`.

## 2026-11-11

### Additions and New Features

- Add native-tool guides, an agent animation guide, structure preparation, Mol* render examples and
  a media encoder for the documented 3N0G, hexokinase and GroEL examples.
- Update README status to describe the completed examples, format-specific playback evidence and
  accepted reviews; add a central verification report and a file-backed execution ledger.
- Record native-tool, structure-preservation, evidence-boundary and forward dependency decisions.
- Correct Mol* screenshot dimensions through the native viewport values setter; verify 640 x 640
  3N0G images and require fresh replay and re-encoding of the other examples before accepting all
  delivery outputs.

### Fixes and Maintenance

- Correct example links to point to the central toolbox verification report.
- Archive the accepted M1-M4 toolbox plan after integration review and manager-authorized closeout;
  update its links and the README, verification report and ledger to reflect completion.
- Remove only the unused temporary npm copy at `LOCAL_ONLY/render/`; retain documented clone and
  all output, native-session, media and structural-reference evidence.

### Developer Tests and Notes

- Structural, dependency, render-delivery and Impress reports are recorded. GIF and MP4 played in
  actual Impress slideshows; animated WebP embedded as an ODP image was blank in the tested version.
  GIF appeared slower than MP4; exact slideshow frame rate was not measured.
  M1-M4 passed specification, quality and integration reviews within the documented limits.
- Focused README, guidance-format and verification/ledger/review Markdown-link checks: 20 passed,
  39 deselected; `git diff --check` passed. The broader suite reported 938 passed, 1 skipped and
  3 failed; see the verification report for the transient link failures and remaining unchanged
  Unicode failure in the research report.
- Quality review checks: encoder pytest 1 passed. Node and shell syntax,
  Prettier, `git diff --check`, and the quality-report link check passed (1 passed, 50 deselected).
- The tested ChimeraX mmCIF trajectory export repeated coordinates; the checked PDB handoff is
  documented as a release-specific observation, with original mmCIF inputs preserved.
- Final closeout checks: all Markdown-link, README-first-paragraph and guidance-format tests passed
  (60 passed); `git diff --check` passed. The broader suite result remains 938 passed, 1 skipped
  and 3 failed, including the
  unchanged research-report Unicode citation-marker failure and earlier transient link failures.
  The TS18003 empty-TypeScript-glob gate limitation and 10 moderate dependency advisories remain.

### Additions and New Features

- Add a README landing page describing the teaching use cases, research-stage status, toolbox
  approach, and routes to the plan and project notes.
- Save the protein animation toolbox plan in
  [protein_animation_toolbox.md](archive/protein_animation_toolbox.md), covering tool
  research, teaching examples, evidence boundaries, and acceptance checks.
- Record human guidance and the capability-collection design direction, including optional Blender
  use after reported Mac instability and a possible future Rust port of Illustrate.

### Fixes and Maintenance

- Synchronized shared style guides, tests, and repository support files from the starter template.

### Developer Tests and Notes

- README paragraph and Markdown link checks: 33 passed; `git diff --check` passed.
- Documentation only; no tools installed, renderers launched, or animations generated.
- Leave the existing untracked root research report unchanged.
