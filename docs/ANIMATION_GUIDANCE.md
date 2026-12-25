# Agent animation guidance

Read the request and [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md). Use [TOOLS.md](TOOLS.md)
to find the closest example for the requested representation, science and delivery.

For a changing view of a fixed structure, start with the
[molecular structures gallery](animations/STRUCTURES.md) and its
[classroom notes](../examples/showcase/README.md). Keep the selection, colors, motion
and timing in one script in [builders/](../builders/). See the
[animation builder recipes](tools/ANIMATION_BUILDERS.md) for reusable helpers and examples.
The classroom downloader reads [inputs.txt](../examples/showcase/inputs.txt). The original examples use the separate download set
in [inputs.py](../protein_animator/inputs.py). See
[CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) for how builders call the library.

For a conformational comparison, use the fixed overview and close-up in the
[molecular motion studies](../examples/molecular_motions/README.md). Register the reviewed
poses on a stable region, then frame each view across the whole study. Use a fixed inset
camera chosen to show the feature named in the opening question. Identify when a hold or
cut shows a deposited pose and when an interpolation illustrates a change. Keep visual
emphasis tied to the teaching question and check that it leaves the pose and landmark
positions unchanged. [Animation builder recipe](tools/ANIMATION_BUILDERS.md#compare-experimental-poses)

For an illustrated process, see the [replication fork](../examples/replication_fork/README.md).
It combines two native Rust SVG projections with drawn DNA. Identify which geometry comes
from a deposit, what was drawn and which interactions the animation leaves out.

Use the native Rust CLI from sibling `goodsell-oxillustrate-rs` as the canonical renderer and visual
gold standard for Goodsell figures and animations. See [OXILLUSTRATE.md](tools/OXILLUSTRATE.md).
Mol* remains the route for smooth surfaces and interactive views. Preserve hexokinase's scientific
preparation and motion when adding transparent delivery. The initial Rust integration covers the
3N0G still and complete GroEL rotation; the ATP example adds authored rigid-rotor staging.
Adoption is a human decision, while rendered quality, fidelity and delivery remain separately checked.
Expose an upstream gap with a bounded reproducer rather than silently switching renderer.
Use current source as the authority for native framing semantics; retain one rotation origin,
scale and depth-safe framing across frames. For SVG, keep the original projected positions
when removing the trimmed viewBox. For native PNGs, reconstruct a fixed
RGBA canvas from native crop-origin metadata; never independently recenter trimmed frames or
restore the obsolete `trim:false` scene key. Preserve native alpha rather than inferring it from
white pixels. Use one whole-motion union crop, including outlines and labels, with fixed padding
and one aspect per clip. Flatten MP4 and GIF onto white.

Use WebP quality 95 for full-size loops and posters. Use
[quality 90](REPO_STYLE.md#screenshot-format) for documentation previews, stills and screenshots.
Keep the original alpha. See [MEDIA.md](tools/MEDIA.md) for the encoder settings.

1. Identify the protein, experimental states or trajectory, biological assembly, intended teaching
   point and requested media. Verify primary structural records rather than trusting a familiar PDB
   identifier or an external LLM's recommendation.
2. Preserve original inputs and record the hashes used for each render. Inspect sequences, chain
   identity, missing residues and atoms, alternate conformers, occupancies, ligands and mutations.
   Check that the builder's selection and assembly assumptions hold for the revision in use.
   Record every selected omission. Keep an entire requested assembly. Use a renderer that can
   preserve it when legacy formats cannot.
3. Choose a scientific motion class: changing viewpoint, experimental endpoint interpolation,
   simulation, predicted mode or authored staging. State the classification beside the delivery.
   Interpolation and selected playback speed establish neither a pathway nor kinetics. Disclose
   frozen-head clashes in authored rotor motion. Require a camera transform determinant of +1:
   preserved distances alone do not rule out mirrored molecular handedness.
4. Prefer native algorithms and commands. Check actual coordinate handoffs for atom identities,
   coordinates, frame count and ligand registration. Compare the imported result, not merely the
   exporter return code. Treat unmatched ligands separately from protein morphing.
5. Select illustrated spheres or a smooth molecular surface deliberately. Preserve a useful camera,
   projection, scale, color palette and background. Inspect ligand visibility throughout motion;
   disclose transparency or cutaways. Compare real images at teaching size.
6. Render in a fresh process, inspect intermediate frames and playback, encode requested media,
   and test the seam. Check browser and Impress slideshow behavior separately.
7. Replay from the documented inputs and commands. Compare input hashes with the render record
   when reproducing a specific run. With a newer deposit revision, review the structure and repeat
   the checks affected by the change. Assess a fresh-process rebuild against the intended teaching,
   visual and playback outcome. Render bytes and pixels may change. Deliver media, a poster, native
   scripts/settings, structural references, a short method note and the actual verification record.

Keep observations separate: correct scientific preparation, file fidelity, visual acceptance,
decodability, application playback and reproduction are different evidence. Repair a failed check,
repeat the affected check and update the example record. Do not silently call a partial milestone
complete. Leave the active plan in place while any required check remains outstanding.

Plan a blocking limit when it meets a real need or addresses a demonstrated failure. Treat results
from a given run as observations.

Run graphics experiments sequentially on this Mac. Keep Blender optional and do not launch it for
these initial examples. Use the repository Python bootstrap for repo scripts and each external
application's own runtime for native scripts. Add helpers only for gaps exposed by the examples;
a viewer, orchestration framework, adapters, MCP server and custom recipe schema remain deferred.
