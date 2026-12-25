# Molecular motion verification

This record covers the ten classroom studies prepared on December 24, 2026. See
[STRUCTURES.md](STRUCTURES.md) for the primary references, selections, omissions and scientific
limits, and [README.md](README.md) for the build commands and chapter times.

## Scientific scope and inputs

Seven studies draw on the historical MolMovDB reports. The ribosome, nucleosome and proteasome
studies use newer primary structural studies. Each comparison uses coordinates prepared from the
deposits linked in [STRUCTURES.md](STRUCTURES.md). An independent mmCIF read verified 20 RCSB
entries and the separately exported 2DN1 assembly 1, recording identifiers, atom rows, chain
coverage and SHA-256 hashes. Selection review checked sequence and chain assignments, modeled
coverage, alternate positions, occupancy and retained ligands.

Hemoglobin, GroEL, Taq and adenylate kinase interpolate selected atoms between experimental
holds. The other six studies cut between registered experimental poses. Interpolated shapes,
ligand reveals, view emphasis, and chapter timings illustrate the comparisons. The deposits
support the endpoint geometry. The videos leave molecular pathways and kinetics open. The
editable UDG schematic depicts the native glycosidic bond and the intact backbone after
hydrolysis. The molecular comparison uses two distinct analog systems. [uracil_excision.svg](../../docs/figures/uracil_excision.svg)

## Registration and coordinate fidelity

- The 2DN1 assembly check applied both deposited assembly operations to the asymmetric unit.
  The 5,012 expanded rows agreed in atom identity, alternate position, element, occupancy and
  coordinates at the precision of the deposit. The display retains both alpha-beta dimers,
  all four hemes and all four bound oxygen molecules in the oxy hold.
- For all ten studies, the prepared hold selections in both panels were matched back to
  their source atom identities and independently reconstructed from the reported rigid fit.
  Observed registration determinants were +1 to numerical precision. The fitted-anchor RMSDs
  for all 13 fits were recalculated from the paired sites. Examples include 0.93 &Aring; over
  285 hemoglobin C&alpha; sites and 1.38 &Aring; over 944 ribosomal 16S phosphorus sites.
- The matched-anchor regression uses a reordered anchor set with a known nonzero RMSD and
  verifies that a ligand follows the same transform. Reversing all 6ESH atom rows also
  reproduced the reported nucleosome anchor RMSDs. [test_motion_geometry.py](../../tests/test_motion_geometry.py)
- The native projection probe compared projected landmark centers with raster readback after
  crop-origin restoration. The center differences were within 0.009 pixels across the
  tested rotations, depths and exposures. The overview and inset each retain a fixed proper
  rotation, origin and scale through the study. Full and focus layers share their panel's
  projection so emphasis leaves the landmarks in place.

## Native scene readback

An independent readback passed the emitted mmCIF and scene settings through the Rust renderer's
structure loader and scene preparation. It sampled both panels in all 22 experimental holds and
at the midpoint of each of the four interpolations. Across 52 panel samples, imported atom
identities, alternate positions, occupancies and coordinates agreed with the exported mmCIF.
Coordinates in the experimental holds agreed with the registered deposits to the six-decimal
precision of the export. The sampled midpoint coordinates agreed with the authored interpolation
at that precision. The readback checked visible atom membership, projected centers, styled radii
and crop clearance in 88 full and focus layers. For the four two-pose cut studies, comparison
replay references the same fitted scenes as the explanation holds.

Each study's `render.json` records the input and renderer hashes, both cameras, the pose and
phase schedule, derived mmCIF hashes and the selected poster frame. A separate provenance check
verified the renderer, the deposited inputs used by each study and all 524 derived mmCIF files
against those hashes. The chapter receipt records the source study receipt hashes and the final
explanation frame held at each reel cut.

## Classroom image checks

Sampled native stills were reviewed at 800 x 450 on white. Hemoglobin was also sampled on a
dark matte. The table reports what the opening, comparison and explanation samples made
visible, with the relevant selection limits or spot checks. The delivered posters and loops
appear in [MOTIONS.md](../../docs/animations/MOTIONS.md).

| Study | Observation |
| --- | --- |
| Hemoglobin | The reference and moving dimers read separately. Four heme exposures and the oxy-hold oxygen marker are visible. The two inset guides distinguish the contact that opens from the contact that closes. |
| GroEL | The side cutaway marks the 18.5 &Aring; rise of the apical landmark. The axial inset exposes the wider cis rim. The revised ADP and Mg label clears the lower ring in the capped sample. |
| UDG | The trapped analog has a visible base-to-sugar connector. The detached product has a visible gap, with both flanking DNA links retained. The standalone native-bond schematic was readable at widths of 900 and 1320 pixels. |
| Ribosome | The P/P and P/E views retain the same anticodon site and distinguish the two CCA tip locations. The rotated overview marks the RRF in the recycling-factor-stabilized pose. |
| Nucleosome | The wrapped end provides a visual reference for the displacement at pair -63 in classes 1 and 3. The class 4 pointer identifies the last modeled pair, -59. The H2B L1 close-up distinguishes the loop from the neighboring duplex. |
| Proteasome | The cutaway exposes the substrate and labeled pore loops. The Rpt4 marker remains clear of the label text in both poses. The drawn ubiquitin tag is visually separate from the threaded polypeptide. |
| Taq polymerase | The inset separates the Asp610 and Arg660 guides from the protein trace. The incoming ddCTP is visible in both endpoint samples as the fingers close around it. |
| LacI | The operator-bound overview shows the duplex and the inducer-bound overview resolves two IPTGs. The core inset shows the change in the cross-dimer gap. The shorter inducer-bound trace reflects the unresolved headpieces. |
| SERCA | Both deposited calcium sites are visible in the explanation hold, after partial overlap of site I in the opening view. The fixed inset marks Glu309 and the E2-mimic magnesium, while the overview identifies the membrane sides and cytoplasmic domains. |
| Adenylate kinase | The two nucleotide-binding domains approach the CORE from distinct directions. The revised LID label clears the moving trace in the sampled views, and Ap5A appears in the closed explanation hold. |

## Delivery and playback checks

- All ten standalone MP4s decoded as silent 1600 x 900 H.264 with 300 frames at 20 fps on a
  white matte. The 800 x 450 GIF and animated WebP versions decoded with 15-second timelines
  and indefinite repeat. GIF uses a white matte. Animated WebP retains alpha and stores holds
  with frame durations. The full-size posters and the 960 x 540 gallery loops and posters
  decoded with alpha. Both sets of posters showed the final labeled explanation.
- Decoded samples from each MP4, GIF, standalone WebP loop and gallery loop followed the opening,
  comparison and explanation phases. The 13.95 s sample still showed the final explanation.
  The 14.00 s and 14.95 s samples showed the opening question, so the end and start of the loop
  returned to the same view. Encoded focus samples showed the expected change from the start to
  the settled exposure. The sampled MP4 labels, captions and source markers were readable at
  800 pixels wide on white.
- The silent `motions.mp4` decoded all 3,000 frames at 20 fps over 150 seconds. The chapter
  metadata and the study receipt hashes agreed with the reel receipt. Each 15-second chapter
  began with a keyframe showing its own opening question. The decoded frames showed the final
  explanation for the last 21 frames of each chapter.

Browser and Impress slideshow playback, player chapter navigation, uninterrupted on-screen
pacing and projector legibility remain unverified.

## Fresh-process reproduction

The production run followed [README.md](README.md) using the cached deposits. It launched the ten
builders in separate Python processes, then encoded the chaptered reel and captured the gallery.
The observed tools were Python 3.12.16, NumPy 2.5.5, `illustrate` 26.12.0, `rsvg-convert` 2.63.5,
FFmpeg and FFprobe 9.1, and Pillow 13.0.0 with libwebp 1.6.0. Fontconfig resolved Atkinson
Hyperlegible Next.

A second run verified the hashes of all 21 cached inputs against the input audit and checked
each study receipt against its inputs and the renderer executable. Ten fresh processes rendered
44 samples in a separate directory. The samples covered opening questions, experimental holds,
interpolation midpoints and comparison replay as applicable. The recorded state and source
labels and both panels' selected atom counts matched the production receipts at the sampled
times. Both cameras in every study had proper rotations. Visual review at 800 x 450 on white
checked captions and teaching cues in the overview and inset.

Two complete builders also ran again with separate output from the same cached inputs.
Adenylate kinase exercised endpoint interpolation and SERCA exercised cuts and comparison
replay. Each rebuilt MP4 decoded all 300 frames over 15 seconds. The animated WebP decoded with
alpha and the GIF with a white matte. Both ran for 15 seconds. Decoded MP4 samples showed the
explanation-to-question cut at 14 s, and all three moving formats ended on the opening question.
Both rebuilt posters showed the designated explanation frame with alpha.
