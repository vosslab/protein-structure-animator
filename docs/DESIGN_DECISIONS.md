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

### A schematic replication fork with native SVG proteins

**Decision.** Draw the parental DNA and use Rust `illustrate` to export each enzyme
pose as SVG. Overlap the enzymes' approaches and show one continuous fork advance.

**Why.** A pause before topoisomerase arrives suggests an obligatory wait. The evidence
supports overlapping activity. The bracket shows how one turn of constrained DNA
changes as helicase advances. Reusing the SVG poses keeps the vector loop under 20 MiB.

**Consequence.** The protein scales and timing serve the diagram. Identify the structural
sources, omissions and staged motion beside the example. Keep the fork separate from the
twelve single-structure gallery clips.

**Owner.** [Fork builder](../builders/build_replication_fork.py) and
[example notes](../examples/replication_fork/README.md).

### Fixed-aspect README motion previews

**Decision.** Embed continuous WebP loops in the [README](../README.md) with one fixed aspect
and a matching reduced-motion poster per example. The classroom collection keeps its 10- and
15-second timings. GroEL, hexokinase and ATP synthase use five-second previews.

**Why.** Readers can compare the structures without rendering local files. One crop per
molecule fits both long helices and compact assemblies while preserving proportions.

**Consequence.** The README owns its captions and links. The capture helper only updates images
in [screenshots/](screenshots/), preserving the gallery when new examples are added.
Keep local frames, scenes and full encodings under `output/`. Retain the original gallery
assets and their capture records.

**Owner.** [MEDIA.md](tools/MEDIA.md) and
[capture_readme_visuals.py](../devel/capture_readme_visuals.py).

### Preserve native alpha and registration

**Decision.** Use WebP quality 95 for full-size loops and posters, and quality 90
for README previews and stills. Keep the original alpha.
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
Display the final 480 x 720 ATP gallery canvas at 360 pixels wide in the README.

**Why.** A reflected camera preserves distances but reverses molecular handedness and apparent
rotation. Corrected native frames and teaching-size inspection support the chosen composition.

**Consequence.** Check camera orientation as well as distances. Preserve the fixed cutaway, source
axis and signed rotor motion. Keep the complete native canvas and one aspect at every display size.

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

### Separate playback and replay evidence

**Decision.** Record media decoding, browser playback, Impress playback and fresh-process replay as
separate checks. Keep the plan active until required checks pass and are reviewed.

**Why.** A successful render or encode does not show that an application plays the result or that
the documented commands reproduce it from a clean process.

**Consequence.** Do not claim M4 complete before playback and replay evidence is recorded. Complete
specification, quality and integration reviews before proposing archive.

**Owner.** [toolbox verification](active_plans/reports/toolbox_verification.md) and
[execution ledger](active_plans/workstreams/toolbox_execution.md).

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

**Consequence.** Keep the deposited 1OEL assembly, two-tone course colors, fixed 640 x 640 framing
and native viewpoint-only motion. This timing is specific to the course recipe.

**Owner.** [biochem.py](../examples/groel_rotation/biochem.py).

### Molecular animation builders

**Decision.** Give each showcase animation a builder under `builders/`.
Keep shared coordinate handling, camera geometry, rendering and delivery in `protein_animator/`.

**Why.** Each example needs its own selections, colors and motion. Several builders use the
same coordinate checks, camera math and frame encoding.

**Consequence.** Builders run directly or together through the showcase command. The library
calls [encode_loop.py](../tools/encode_loop.py) through its command line so the tool also
works independently.

**Owner.** [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) and
[examples/showcase/render.py](../examples/showcase/render.py).
