# Design decisions

<!-- VENDORED HEADER: START -->
Record each durable decision about how this code and repository are shaped, once it is settled, with
the reasoning a later reader needs. Guidance Neil Voss states belongs in
[HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), dated history in `docs/CHANGELOG.md`, open discussion in
`docs/active_plans/decisions/`. [PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

Write each decision as a level-three heading with these four fields. `Owner` names the
authoritative code or contract document, rather than a person.

```markdown
### <decision title>

**Decision.** <the durable direction>

**Why.** <the reason it was chosen>

**Consequence.** <the constraint a future change preserves>

**Owner.** <the authoritative code or contract doc>
```

### Separate initiation from fork progression

**Decision.** Use a wide origin view for two loading events. Zoom to the right-hand
fork and revisit that fork separately for the twist prediction.

**Why.** A side view of an opaque protein hides the gap through which DNA enters.
Pair the experimental complexes with a diagram showing where the strand enters.

**Consequence.** Keep the strand colors and travel directions consistent. Identify
the species used as structural proxies and distinguish the staged motion from the
experimental states. Let each builder choose its teaching still once so the SVG
fallback and README poster show the same moment.

**Owner.** [Origin builder](../builders/build_replication_origin.py) and
[shared drawing functions](../protein_animator/replication.py).

### A schematic replication fork with native SVG proteins

**Decision.** Draw the parental DNA and use Rust `illustrate` to export each enzyme
pose as SVG. Start the visible segment beyond the origin. Advance the fork only
after helicase reaches the duplex. Pause for an eight-second gyrase close view with
two staggered backbone breaks, a second duplex passing through and resealing. Return
to the overview for visible strain relaxation.

**Why.** Students can follow separation at helicase, identify the type II break and
compare the width of one turn as strain relaxes. Origin opening and helicase loading
take place outside the illustrated segment.

**Consequence.** Offset the projected backbones around the helix to keep the two
grooves distinct as the pitch changes. Mark only the two type II backbone breaks in
the close view and retain all drawn bases. The protein scales and timing serve the
diagram. Identify the structural sources, omissions and staged motion beside the
example. Keep the fork separate from the twelve single-structure gallery clips.

**Owner.** [Fork builder](../builders/build_replication_fork.py) and
[example notes](../examples/replication_fork/README.md).

### Split type II and type IB mechanisms

**Decision.** Keep the bacterial gyrase type II mechanism in the fork chapter and
deliver human Top1 type IB as a separate 18-second companion from 1A31.

**Why.** The type II mechanism uses two staggered backbone breaks and duplex passage.
The type IB mechanism uses one nick with the opposite backbone intact and controlled
rotation during relaxation.

**Consequence.** The seven bacterial `CLIPS` form the 112-second film. The 360-frame
type IB companion stays in `output/replication_top1/`. Its drawn nick removes no DNA
base and reseals after the relaxation view.

**Owner.** [Top1 builder](../builders/build_replication_top1.py) and
[TYPE_IB.md](../examples/replication/TYPE_IB.md).

### A connected replication series

**Decision.** Deliver seven independently runnable replication chapters. Their order is
origin, fork, priming, leading, lagging, maturation and termination. The chapter order is an
implementation decision for the requested series.

**Why.** Each stage needs room for its main protein action, while the ordered sequence gives
instructors a coherent route from origin opening to chromosome separation.

**Consequence.** Keep shared strand colors and polarity consistent across builders. Keep each
chapter's scientific limits and source choices in
[examples/replication/README.md](../examples/replication/README.md).

**Owner.** [render.py](../examples/replication/render.py) and
[README.md](../examples/replication/README.md).

### Shared replication staging

**Decision.** Store reviewed native protein poses in one named registry and draw common DNA and
RNA geometry with shared synthesis primitives. Each teaching event remains in its own builder.

**Why.** The same protein can recur at a defined molecular pivot with its reviewed author chains,
optional asymmetric-unit selection, camera rotation, colors and scale. Strand polarity and primer
appearance also need one durable representation across chapters.

**Consequence.** Builders request named poses and place them on authored substrates. The shared
export records each concrete native pose file and input hash. Each builder declares a
`replication.Chapter` with its timed scene, title, SVG description and named editable stills.
Use that metadata in the SVG loop and every still. Choose the fallback and poster from
the same sampled teaching pose.

**Owner.** [replication_proteins.py](../protein_animator/replication_proteins.py),
[replication.py](../protein_animator/replication.py) and
[synthesis.py](../protein_animator/synthesis.py).

### C-alpha coordinate motion

**Decision.** Represent the five paired endpoint motions as registered C-alpha sites and the
three explanatory gate motions as authored rigid hinges. Match paired sites by author chain,
label sequence ID and component ID; retain each deposit's author residue number and insertion
code. Use a proper Kabsch registration on declared anchor ranges, then interpolate domain
rotations while constraining adjacent distances and new short contacts. The paired motions are
4MZ9 to 1EYG, 8VAL to 8VAQ, 6QEL to 6QEM, 5FKU to 5FKV and 8OO6 to 8OOY. The authored hinges
are human Top1 1A31, gyrase 6RKS and Topo IV 4I3H.

**Why.** Equivalent polymer positions can retain different deposited author numbering. Proper
registration and constrained groupwise interpolation retain the endpoints while avoiding a
straight-line collapse between domains. The three hinge examples explain their gate or cap
motions without presenting them as measured trajectories.

**Consequence.** [motion_sites.py](../protein_animator/motion_sites.py) owns first-model
polymer C-alpha selection, correspondence and derived mmCIF readback.
[motion.py](../protein_animator/motion.py) owns registration, hinge transforms and motion
records. [morph.py](../protein_animator/morph.py) owns groupwise interpolation and constraints.
[replication_proteins.py](../protein_animator/replication_proteins.py) declares reviewed motions;
[replication.py](../protein_animator/replication.py) writes the derived C-alpha `.cif` samples and
records their hashes and frame use in `render.json`. Builders retain timing, placement and
teaching staging. Original manifest inputs remain immutable. Native protein views use a 520-square
viewport, with a 640-square Top1 viewport preserving the opened cap. Check each native crop before
compositing and retain the molecular pivot when placing its whole-motion union box.

**Owner.** [motion.py](../protein_animator/motion.py) and
[replication_proteins.py](../protein_animator/replication_proteins.py).

### A continuous classroom film

**Decision.** Use a shared frame schedule and chaptered H.264 encoder for the 112-second
bacterial film and the 40-second protein close-up reel. Hold the finished state of each
bacterial chapter during its standalone loop's replay second before cutting to the next chapter.

**Why.** Directly joining standalone loop videos would show the opening state again at a chapter
boundary, obscuring the completed teaching event.

**Consequence.** The replication combiner checks completed chapter frame sequences and requires
a common frame rate and canvas. Feed the chapter encoder one contiguous PNG sequence. It uses
frame intervals for chapter titles and boundaries, places a keyframe at each chapter start and
composites on white. Standalone chapter loops retain their fade and restart.

**Owner.** [delivery.py](../protein_animator/delivery.py), [render.py](../examples/replication/render.py)
and [build_replication_closeups.py](../builders/build_replication_closeups.py).

### README highlights and animation galleries

**Decision.** Feature examples from each animation category in [README.md](../README.md).
Pair bacterial gyrase at the fork with human Top1 to compare staggered cuts in two backbones
with a single nick. Link to dedicated galleries for [DNA replication](animations/REPLICATION.md),
[virus capsids](animations/CAPSIDS.md), [molecular structures](animations/STRUCTURES.md) and
[molecular machines](animations/MACHINES.md). Embed continuous WebP loops with one fixed aspect
and a matching reduced-motion poster per example. The classroom collection keeps its 10- and
15-second timings. The machines gallery shows the five-second transparent GroEL view alongside
the 20-second gold-and-blue course turn on white. ATP synthase and hexokinase use five-second
previews.

**Why.** Readers can see the range of animations at a glance and browse examples by topic.
One crop per molecule fits both long helices and compact assemblies while preserving proportions.

**Consequence.** Keep captions and links in the Markdown pages. Reuse existing tracked previews
in gallery pages and README highlights. The capture helper updates published loops and their
reduced-motion posters under `docs/animations/`. Keep local frames, scenes and full encodings
under `output/`. Retain capture records for existing gallery assets.

**Owner.** [Animation highlights](../README.md#animation-highlights),
[MACHINES.md](animations/MACHINES.md), [MEDIA.md](tools/MEDIA.md) and
[capture_readme_visuals.py](../devel/capture_readme_visuals.py).

### Published media by purpose

**Decision.** Keep published loops with their posters under `docs/animations/`. Group the numbered
capsid previews and the comparison under `docs/animations/capsids/`. Use `docs/figures/` for
standalone figures and plates, and `docs/screenshots/` for captures of application interfaces.

**Why.** Preview pairs serve the same embed, including its reduced-motion view. Figures, plates
and application captures serve different reading tasks.

**Consequence.** Update embeds, download references and capture destinations together when an
asset moves. The Markdown galleries share tracked media with the README highlights. Keep generated
frames, scenes and full deliveries under `output/`.

**Owner.** [MEDIA.md](tools/MEDIA.md) and
[capture_readme_visuals.py](../devel/capture_readme_visuals.py).

### Preserve native alpha and registration

**Decision.** Use WebP quality 95 for full-size loops and posters, and quality 90
for documentation previews and stills. Keep the original alpha.
Place each trimmed Rust frame on the fixed canvas using the recorded crop origin.
Use one padded crop for the whole motion. Composite MP4 and GIF onto white.

**Why.** The moving fork exceeded 20 MiB with lossless color. Quality 95 keeps the
resolution and frame rate. Quality 90 reduced the combined size of thirteen README
loops by 15 percent. The labels and highlighted atoms remained clear.
Native alpha preserves white atoms and outline coverage.
Centering each trimmed frame separately can make the molecule wobble.

**Consequence.** Require the current sibling metadata interface rather than obsolete `trim:false`
scenes. Avoid chromakey and fake structural anchors. Native GroEL and Mol* hexokinase alpha
opt-ins write separate output directories, preserving opaque example deliveries. Verify real
decoded RGBA, light/dark playback and fresh-process replay separately.

**Owner.** [OXILLUSTRATE.md](tools/OXILLUSTRATE.md), [MEDIA.md](tools/MEDIA.md),
[encode_loop.py](../tools/encode_loop.py) and
[capture_readme_visuals.py](../devel/capture_readme_visuals.py).

### Authored ATP synthase motor

**Decision.** Use one complete 8DBU epsilon-down E. coli assembly. Rotate label chains G-R as one
rigid rotor against a frozen head/stator and stationary ligands, with a fixed stator cutaway,
schematic membrane and sparse labels.

**Why.** Primary structural evidence supports this complete subunit assembly and compact epsilon
state, while a simple rotor illustration makes the motor relationship visible.

**Consequence.** Preserve the original input, uncut per-frame coordinates and explicit omitted-atom
identities. Describe the engineered construct and missing residues honestly. The motion is authored
mechanical illustration, not a sterically validated catalytic trajectory, kinetics or chemistry;
rigid rotation through a frozen head can clash. Do not infer nucleotide conversion from head ATP.

**Owner.** [atp_synthase_alpha.md](archive/atp_synthase_alpha.md) and
[atp_synthase_science_feasibility.md](active_plans/reports/atp_synthase_science_feasibility.md).

### Preserve molecular handedness in cameras

**Decision.** Use a proper determinant +1 ATP camera rotation, with column equal to negative local
x. Reject the exploratory reflected view and regenerate all coordinate handoffs before rendering.
Display the final 480 x 720 ATP gallery canvas at 360 pixels wide in the
[molecular machines gallery](animations/MACHINES.md#atp-synthase-motor) and use a smaller
embed in the README highlights.

**Why.** A reflected camera preserves distances but reverses molecular handedness and apparent
rotation. Corrected native frames and teaching-size inspection support the chosen composition.

**Consequence.** Check camera orientation as well as distances. Preserve the fixed cutaway, source
axis and signed rotor motion. Keep the complete native canvas and one aspect at every display size.
Fit the c-ring centroid plane to find the axis, orient it toward the F1 head and use the position
of subunit a to set the side view in a right-handed basis. Validate the polymer chain groups, ring
geometry and relative head and subunit-a positions for the deposit in use.

**Owner.** [render_oxillustrate.py](../examples/atp_synthase_motor/render_oxillustrate.py),
[test_atp_synthase_geometry.py](../tests/test_atp_synthase_geometry.py) and
[atp_synthase_render.md](active_plans/reports/atp_synthase_render.md).

### Documented capability collection

**Decision.** Organize the project around accessible tools, reproducible examples, and agent
guidance. Examples are adaptable references; the agent chooses how to combine capabilities.

**Why.** The human explicitly prefers well-documented tools over designing a perfect workflow.

**Consequence.** Select tools through concrete experiments. Keep Blender optional, and defer any
universal orchestration framework or renderer interface until a demonstrated need exists.

**Owner.** [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md) and the
[toolbox plan](archive/protein_animation_toolbox.md).

### Native tools without a shared framework

**Decision.** Keep the toolbox as documented native tools and scripts. Add no new application,
API, adapter layer or recipe format without an example that demonstrates the need.

**Why.** The examples can combine existing native capabilities, while a shared abstraction would
add maintenance without demonstrated reuse needs.

**Consequence.** Each example records its own native commands and settings. The agent chooses the
combination that fits the scientific request.

**Owner.** [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) and the
[toolbox plan](archive/protein_animation_toolbox.md).

### Preserve structures and verify handoffs

**Decision.** Preserve original mmCIF inputs. Use the tested native PDB trajectory for the current
hexokinase renderer handoff because the tested ChimeraX mmCIF export repeated coordinates.

**Why.** Direct comparison found that PDB preserved atom identities and coordinates for this
trajectory while the local mmCIF export did not preserve motion.

**Consequence.** Compare identities and coordinates after export and import, including glucose
registration. Do not generalize this format failure to other releases or structures.

**Owner.** [CHIMERAX.md](tools/CHIMERAX.md) and the
[hexokinase example](../examples/hexokinase_closure/README.md).

### Accept compatible deposit revisions

**Decision.** List required accessions and retrieve missing mmCIF files from RCSB. Preserve the
original local files. Validate deposit identity and finite coordinates at download and apply the
entry, model, chain, selection and assembly checks the individual builders need. In the downloader
and builders, check anonymous 1OEL and 8DBU assemblies by matching remapped polymer entity and
original author chain pairs against the accessioned companion deposit. These assemblies use `XXXX`
in both identity fields.

**Why.** A revised deposit can support the same lesson. Compatibility depends on the structure
used by the recipe. A published coordinate file's hash identifies one revision's bytes.

**Consequence.** Review source revisions and repeat the affected structural and presentation checks.
Validate retained files and download candidates before use. Reach the render boundary with the
selected model 1 rows and teaching-site checks complete in memory. For filtered inputs, read
back every selected atom field before atomically installing `selected.cif`. For direct inputs,
recheck the deposit hash before rendering. Record the original deposit hash as `deposit_sha256`
and the renderer input hash as `source` in a molecular `Structure` render record. Repeat stale
ATP preparation from the revised input and review the rebuilt lesson.

**Owner.** [inputs.py](../protein_animator/inputs.py),
[structures.py](../protein_animator/structures.py),
[views.py](../protein_animator/views.py),
[inputs.txt](../examples/showcase/inputs.txt) and [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md).

### Separate playback and replay evidence

**Decision.** Record media decoding, browser playback, Impress playback and fresh-process replay as
separate checks. Use documented inputs and commands to rebuild a working lesson. Preserve integrity
records for original structural inputs while allowing rendered images and encodings to evolve.

**Why.** Playback evidence shows how each application presents the delivery. Fresh-process replay
shows that the documented lesson can be rebuilt. Original structures and rendered media carry
different fidelity requirements because visual and encoding improvements can change the delivery.

**Consequence.** Record playback and replay evidence separately. Retain structural input provenance
and the scene and motion records needed for reconstruction. Review the rebuilt lesson for its
teaching, visual and playback outcome.

**Owner.** [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md).

### Keep dependency requirements forward-compatible

**Decision.** Specify current dependencies with open-ended `>=` minimums. Record tested versions as
observations rather than pins.

**Why.** The project requires current releases and does not want dependency requirements to block
forward updates.

**Consequence.** Refresh lockfiles forward and document the resolved versions used for each
verification run.

**Owner.** [TOOLS.md](TOOLS.md) and dependency requirements.

### Use type-aware Oxlint

**Decision.** Use one TypeScript compiler and run Oxlint with `oxlint-tsgolint` for type-aware
checks. Keep the Mol* browser globals and CLI progress and error logging scoped to
`examples/render_molstar.mjs` in the local Oxlint configuration.

**Why.** Installing TypeScript twice under different names can leave competing links for `tsc`.
Oxlint uses its own backend for type-aware checks.

**Consequence.** Keep a single compiler dependency. The current dependency tree has no
minimatch consumers, so it requires no override.

**Owner.** `package.json`, `package-lock.json` and `.oxlintrc.json`.

### Set screenshot dimensions through Mol* state

**Decision.** Set screenshot dimensions through Mol*'s native viewport values setter and verify the
resulting PNG dimensions before accepting a render.

**Why.** The previous assignment produced 638 x 638 PNGs despite an intended 640 x 640 canvas.

**Consequence.** Verify output dimensions from the actual image files. Regenerate each example and
its encoded media after this fix before treating all outputs as final delivery.

**Owner.** `examples/render_molstar.mjs` and the
[render delivery report](active_plans/reports/render_delivery_verification.md).

### Canonical Goodsell rendering

**Decision.** Use the native CLI from sibling `goodsell-oxillustrate-rs` as the canonical renderer
and visual gold standard for Goodsell figures and animations. First integration scope is the
3N0G still and the complete GroEL rotation.

**Why.** The human chose this route. Demonstration checks establish its implemented capabilities
and delivery evidence; they do not reopen adoption as a renderer competition.

**Consequence.** Build the current sibling checkout and invoke its external binary. Preserve native
JSON scenes, original input hashes and observed source/binary provenance. Add no bindings, shared
renderer framework or automatic fallback. Mol* serves surfaces, interactive work and retained
alternatives; existing hexokinase work remains unchanged. Preserve Fortran reference attribution
and historical evidence. The external AGPL-3.0-only binary is not bundled or relicensed here.

**Owner.** [OXILLUSTRATE.md](tools/OXILLUSTRATE.md),
[ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) and the
[oxillustrate integration plan](archive/oxillustrate_integration.md).

### Biochemistry course GroEL timing

**Decision.** Sample 500 evenly spaced viewpoints for one complete GroEL viewpoint rotation and
encode it at 25 fps for 20 seconds.

**Why.** The human found the previous five-second course turn too fast and chose 20 seconds for
the teaching version.

**Consequence.** Share the model 1 assembly check and native rotation with the five-second GroEL
example. Keep all fourteen protein chains and fixed 640 x 640 framing. Publish the course render
record after its WebP encodes. The frame-only command records completion after the normalized PNG
sequence is ready. Sample every second course frame for the white 384 x 384 documentation loop and
pair it with a still from the same source. Keep the 20-second playback duration.

**Owner.** [groel.py](../protein_animator/groel.py), [biochem.py](../examples/groel_rotation/biochem.py),
[capture_readme_visuals.py](../devel/capture_readme_visuals.py) and
[MACHINES.md](animations/MACHINES.md).

### Molecular animation builders

**Decision.** Give each showcase animation a builder under `builders/`. A molecular builder owns
a `structures.Clip` with its PDB accession and an optional name for a second lesson from the same
deposit.
Keep shared coordinate handling, camera geometry, rendering and delivery in `protein_animator/`.
Register the builder and its clip in the molecule catalog for build order, gallery cards and
README preview choices. Derive local media and download names from the clip's output path.

**Why.** Each example needs its own selections, colors and motion. Several builders use the
same coordinate checks, camera math and frame encoding.

**Consequence.** Builders run directly or together through the showcase command. A `Structure`
carries the selected coordinates and atom rows in deposit order, the original path and hash,
the native input path and the output directory. Check filtered atom rows after writing and
reading back the native input. Before preparing the native input, require selected polymer atoms
with populated `_atom_site.label_seq_id` values for each declared author chain. Check required
components such as heme and required author residue positions against matching selected atom rows.
Share `paint` and `paint_ca` for native atom rules. Capsids select label chains and replication
poses select author chains. The renderer uses the first matching rule, so accents and residue
exclusions precede broader color rules.
Drop zero-occupancy rows from filtered selections before checking teaching features. Stop for
selection review when a direct clip would render a zero-occupancy row or any classroom selection
retains an alternate conformer.

Use gallery-owned scene defaults for the classroom molecules and capsid tours. GroEL keeps
its own template. Sample full turns, rocking motions or authored out-and-back angles in
`views.py`. Set fixed framing with the native default maximum sphere radius and any larger
radius declared in the base and reveal rules. Restore both exposures to the same fixed canvas
and blend with premultiplied alpha for a reveal.

**Owner.** [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) and
[ANIMATION_BUILDERS.md](tools/ANIMATION_BUILDERS.md).

### Publish completion after delivery

**Decision.** Use the shared delivery helpers to withdraw `render.json` before replacing render
outputs and publish it atomically after the required frame checks and encoding finish.

**Why.** A downstream combiner needs to distinguish a completed clip from a mixture of old and
new frames left by an interrupted build.

**Consequence.** Leave completed classroom outputs available when a teaching-site check fails
before rendering. Remove surplus numbered files in a generated series when a rebuild shortens it.
Use the standalone [encode_loop.py](../tools/encode_loop.py) for exact frame sequence checks and
loop encodes. Its three digits are a minimum width. Read completed source records before
composing a film. The ATP script withdraws its frame record before replacing preparation or
rendered frames and publishes `rendered_indices` for the completed render request. Capture each
published alpha preview only from a completed five-second ATP, GroEL or Mol* hexokinase render
with the full PNG sequence. Keep the published preview pair when the source is partial.

**Owner.** [delivery.py](../protein_animator/delivery.py), [views.py](../protein_animator/views.py),
[render_oxillustrate.py](../examples/atp_synthase_motor/render_oxillustrate.py) and
[capture_readme_visuals.py](../devel/capture_readme_visuals.py).

### Icosahedral coat symmetry tours

**Decision.** Show fixed coat models at conventional T = 1, 3, 4, 7, 9 and 13 and
trimeric pseudo-T = 21, 27 and 31. Store `(h, k)` as lattice steps and calculate T and
class from them. Record handedness from structural evidence.
Derive each camera's symmetry axes from the deposited assembly operators. Follow a
fivefold vertex, its adjacent twofold edge midpoint and an incident threefold face center,
then return to the starting vertex. Use proper rotations and distribute the roll correction
across the loop. Use `Tour` to share the ordered holds and eased shortest-path turns across
camera poses, incoming-axis cues and gallery stops.

**Why.** The shared camera circuit makes the three symmetry axes easy to find across
capsids in different deposited orientations. The combinations of lattice and coat
architecture show how asymmetric units vary across viruses.

**Consequence.** Keep the selected C-alpha coordinates and require 60 distinct affine transforms
in the deposited assembly expansion. Use the same local deposit hash for geometry and native
rendering. Check that hash against the completed tour when placing lattice walks.
Repeat the deposited-chain color assignments across the 60 asymmetric units. A color can
identify a coat position, a group of fragments or a trimer. Document these groupings, the
depicted coat layers and the omitted components alongside the tours.

**Owner.** [icosahedral.py](../protein_animator/icosahedral.py), [tour.py](../protein_animator/tour.py),
[capsid_shell.py](../protein_animator/capsid_shell.py),
[capsids.py](../protein_animator/capsids.py) and [CAPSIDS.md](../examples/showcase/CAPSIDS.md).

### Synchronized capsid comparison

**Decision.** Give the nine tours a shared timing with holds at the three symmetry views.
Deliver labeled panels in one classroom MP4 and individual published WebP previews with
matching stills. Offer symmetry-view and lattice-class controls in both the full and
capsid-only local galleries.

**Why.** Students can compare the same symmetry view across shells and filter for a lattice
class. One encoded film gives all nine panels a shared playback clock on a slide.

**Consequence.** Scale each shell independently and disclose that choice beside the media.
Reuse held poses during rendering and compositing. Check completed tours for shared timing
before compositing. Keep the fixed grid and lattice walks on `COMPARISON` in the capsid catalog.
Use `CAPSIDS` for individual builds, gallery cards and previews so additional coats can have
tours of their own. Generate both gallery pages from the same template and use the tour
schedule to set the controls' symmetry-view times.
Align visible clips at holds, including clips that resume late during a hold. Pause the group
if a playback request fails.

**Owner.** [build_capsid_comparison.py](../builders/build_capsid_comparison.py),
[capsid_catalog.py](../builders/capsid_catalog.py),
[render_capsids.py](../examples/showcase/render_capsids.py)
and [index.html](../examples/showcase/index.html).

### Capsid lattice reference

**Decision.** Keep the virus examples, ideal lattice lookup and geometry illustrations in
tracked Markdown and SVG. Link experimental coordinate models, published density maps and
VIPERdb templates from the reference. Keep editable SVG annotations with the native scenes for
the axis, handedness and trimer plates. Store the nine walk assignments in `walks.json`.

**Why.** The ideal lattice explains class, handedness and skipped values. Experimental
records show which lattices occur in viruses and what evidence supports each assignment.
Using assembly groups keeps the lattice walks registered when a tour's camera or crop changes.

**Consequence.** Keep density-only entries as reference links. Render tours from deposited
coordinates. Restore each held twofold PNG to its native canvas and project the walk's declared
assembly chain groups through its matching scene. Use the atlas to describe geometry and the tour
notes to record coordinate selections.

**Owner.** [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md),
[figures/capsid_lattices.svg](figures/capsid_lattices.svg),
[capsid_plates/README.md](figures/capsid_plates/README.md) and
[walks.json](figures/capsid_plates/walks.json).

### Capsid download sizes

**Decision.** Pass the 420-pixel maximum side to the encoder for individual capsid picture
loops. Retain the rendered dimensions for the MP4 and poster.

**Why.** The smaller WebP and GIF downloads serve compact looping embeds. The MP4 and poster
retain detail for projection and still inspection.

**Consequence.** `--image-max-side` fits the animated WebP and GIF within the specified bounds
while preserving their aspect ratio.

**Owner.** [capsids.py](../protein_animator/capsids.py) and [encode_loop.py](../tools/encode_loop.py).

### Numbered capsid delivery names

**Decision.** Derive the filename prefix from the `(h, k)` triangulation number, zero-padded to at
least two digits, with `T` for conventional tours and `pT` for pseudo-T tours. Append the short
name and PDB ID, as in `T07_HK97_1OHG` and `pT31_STIV_3J31`.

**Why.** The leading number groups the tours by lattice size and the rest of the stem identifies
the structure when a downloaded file is used on its own.

**Consequence.** Pass `output/showcase/capsids/<stem>` to the encoder's `--output-stem` to write
`<stem>.mp4`, `<stem>.gif`, `<stem>.webp` and `<stem>_poster.webp`. Use the same download basenames
in the local galleries and the same stems with `_demo.webp` and `_poster.webp` in the published
previews. Keep frames, native scenes and `render.json` under `output/showcase/<PDB>/` so the
comparison builder can find the per-structure sources.

**Owner.** [capsids.py](../protein_animator/capsids.py), [encode_loop.py](../tools/encode_loop.py)
and [index.html](../examples/showcase/index.html).

### Register experimental motion poses

**Decision.** Build ten local studies from original RCSB coordinates. Seven take leads from
MolMovDB reports. Ribosome, nucleosome and proteasome use newer structural studies. Use
`landmarks.fit` to register poses on ordered, paired anchors with a proper rigid transform.
Share fixed overview and inset framing, annotation projection and visual emphasis across
the studies. Keep the anatomy, selections, anchor pairs and measurements in each builder.

**Why.** A common reference region and fixed cameras make structural differences easier to
see. Each comparison needs a choice of anchor and landmarks specific to the teaching question.

**Consequence.** Preserve deposited mmCIF files and record input hashes for each run.
Hemoglobin, GroEL, Taq and adenylate kinase use illustrative endpoint interpolation. The
other six cut between registered experimental poses. Document selections, omissions and
the limits of the displayed motion beside the studies.

**Owner.** [landmarks.py](../protein_animator/landmarks.py),
[study_projection.py](../protein_animator/study_projection.py),
[study_art.py](../protein_animator/study_art.py) and
[STRUCTURES.md](../examples/molecular_motions/STRUCTURES.md).

### Teach with motion comparisons

**Decision.** Give each study an independently runnable builder and a 15-second loop
that asks a question and reveals the labeled poses. Publish transparent loops and
reduced-motion posters in a fifth animation gallery. Assemble a seekable 150-second reel
that replaces each loop's return to the question with its final explanatory hold.

**Why.** One study gives students time to predict and compare. The chaptered reel lets
instructors seek to the question and keep the answer visible until the next chapter.

**Consequence.** Use the common chapter order for building and preview capture. Keep the
native uracil excision chemistry in a standalone SVG alongside the UDG analog poses and
link to the human Top1 comparison for the backbone nick.

**Owner.** [study_delivery.py](../protein_animator/study_delivery.py),
[motion_catalog.py](../builders/motion_catalog.py), [render.py](../examples/molecular_motions/render.py)
and [MOTIONS.md](animations/MOTIONS.md).
