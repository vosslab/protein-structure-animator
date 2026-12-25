# Write an animation builder

Keep one runnable script per animation in [builders/](../../builders/). Choose the deposit,
atom selection, colors, motion and teaching cues in that script. The shared tools handle
camera sampling, fixed framing, native rendering and media encoding.

## Edit a rotating view

Declare a `Clip` with the reviewed uppercase PDB ID and call `clip.load()` to select model 1 in
memory. The default residue omission is water. Pass `omit=` to set the residue names to exclude,
including `HOH` to retain that omission. Filtered builds drop zero-occupancy rows and accept
`chain=` to select a single author chain. Set `direct=True` to render the original deposit.
Direct clips write under `output/quaternary/` and apply residue omissions through scene rules.
If a direct clip would render a zero-occupancy row, review the selection or use a filtered clip.
If any selected row has an alternate location, review how the native renderer selects conformers.

Use `structure.require_component` to get the selected coordinates of a teaching feature.
Qualify the component with an author residue number, author chain or element as needed.
It raises an error if the selection is empty. Pass those points to `v.face_site` to bring the
feature to the front of the view.

This standalone recipe aims at benzamidine in 3PTB and checks for calcium and the trypsin chain.
The original script is ready to run from the checkout.
Put specific atom rules first because the native renderer uses the first match.
Edit the offset and swing in degrees, or omit `swing` for a full turn. At 16 fps,
160 views give a ten-second loop. [build_trypsin.py](../../builders/build_trypsin.py)

```python
"""Trypsin and benzamidine (3PTB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CLIP = structures.Clip('3PTB')


def build(binary: pathlib.Path) -> None:
	structure = CLIP.load()
	benzamidine = structure.require_component('BEN')
	structure.require_component('CA', element='CA')
	structure.require_chains('A')
	rules = [v.paint(v.ROSE, residue_name='BEN'), v.paint(v.GOLD, residue_name='CA'),
		v.paint(v.BLUE)]
	angles = v.face_site(structure.xyz, benzamidine)
	angles[0] += 26
	views = v.orbit(angles, rules, 160, swing=22)
	v.render_views(binary, structure, views, 16)


if __name__ == '__main__':
	build(protein_animator.cli.renderer(__doc__))
```

Pass several sites to bring their combined atom centroid to the front. In 1LYZ, select Glu35
and Asp52 by residue name and author number. [build_lysozyme.py](../../builders/build_lysozyme.py)

```python
structure = structures.Clip('1LYZ').load()
glu35 = structure.require_component('GLU', number=35)
asp52 = structure.require_component('ASP', number=52)
angles = v.face_site(structure.xyz, glu35, asp52)
```

Use `require_positions` to check that every highlighted author residue number has selected atoms.
It accepts optional `chain` and `element` qualifiers. For example, the ubiquitin builder checks
its tail with `structure.require_positions(range(71, 77), chain='A')`. Use `require_chains` to
check that each needed author chain has selected polymer atoms, identified by populated
`_atom_site.label_seq_id` values. Run these checks before `v.render_views` so an
incompatible selection leaves previously completed outputs available.
[build_ubiquitin.py](../../builders/build_ubiquitin.py)

## Teach two lessons from one deposit

The original trypsin builder asks how deeply benzamidine sits in its pocket. For a second lesson,
ask where the gold calcium ion is relative to pink benzamidine. Copy the trypsin builder to
`builders/build_trypsin_pocket.py` and give its clip a distinct name.

```python
CLIP = structures.Clip('3PTB', name='pocket')
```

After computing `views`, add the following line before `v.render_views`. The first two paint
rules retain the two sites while the surrounding protein fades in and out.

```python
views = v.reveal(views, rules[:2], .86, pulsed=True)
```

Use letters, digits, underscores or hyphens in the name. Both clips read `output/inputs/3PTB.cif`.
The unnamed clip writes to `output/showcase/3PTB/`, and the named clip writes to
`output/showcase/3PTB_pocket/`. `CLIP.code` stays `3PTB`, and
`CLIP.output_directory` gives the clip's own destination for selected coordinates, frames,
media and `render.json`. Run the new script with the same command as the original, substituting
its path.

## Add a gallery card

For a new deposit, add its PDB ID to [inputs.txt](../../examples/showcase/inputs.txt) and
follow [INSTALL.md](../INSTALL.md#choose-the-input-set). To publish a clip in the offline gallery
and capture previews for the [molecular structures gallery](../animations/STRUCTURES.md),
import the builder and add a `Molecule` entry to `MOLECULES`. Pass the builder's `build` function
and `CLIP` together with its title, group, teaching question and preview settings. Give the second
lesson its own `preview_stem`, such as `trypsin_pocket`, to preserve the `trypsin` preview files.
The `preview_sample` index chooses a still from the sampled WebP loop.
[molecule_catalog.py](../../builders/molecule_catalog.py)

## Refine atom colors and sizes

Set the display radius in `v.paint` alongside the atom selectors. Crambin uses
`v.paint(color, radius=1.1, element='S', residue_range=v.segment(n, n))` for the
sulfur at residue `n`. The smaller spheres help distinguish the two atoms in each
disulfide pair. [build_crambin.py](../../builders/build_crambin.py)

Pass a common selector to `v.chains` to make a qualified rule for each author chain.
The collagen builder uses `v.chains(colors, residue_name='HYP')` with colors tinted
toward rose as the turn progresses. Put these rules ahead of the whole-chain colors.
[build_collagen.py](../../builders/build_collagen.py)

## Reveal a buried site

For a view that retraces its path, give `v.return_views` the start and peak angles. It follows
the authored, unwrapped Euler angles, so `-251.3` keeps the chosen route. Apply
`v.reveal` with just the focus rules to fade the surrounding structure. Use `pulsed=True` to
bring the full view back at the loop seam. In 1MBN, check for heme iron and the myoglobin
chain, then aim toward the whole heme. The gold iron rule precedes the heme color.
Check that the site reads at the peak and on both sides of it.
[build_myoglobin.py](../../builders/build_myoglobin.py)

```python
structure = structures.Clip('1MBN').load()
structure.require_component('HEM', element='FE')
structure.require_chains('A')
heme = [v.paint(v.GOLD, element='FE'), v.paint([.74, .09, .23], residue_name='HEM')]
rules = heme + [v.paint(v.TEAL, residue_name='OH'), v.paint([.4, .72, .88])]
pocket = v.face_site(structure.xyz, structure.require_component('HEM'))
views = v.return_views(pocket, [21.8, -251.3, 0], rules, 160)
views = v.reveal(views, heme, .86, pulsed=True)
```

## Add a capsid tour

Use a `Capsid` to record the reviewed PDB ID, label-chain colors, lattice steps, any pseudo-T
designation or Class III handedness, and the teaching question. Call `capsids.build(binary, CAPSID)`
from the standalone builder. To add a gallery-only tour, import that `CAPSID` as
`NEW_CAPSID` in [capsid_catalog.py](../../builders/capsid_catalog.py) and set
`CAPSIDS = COMPARISON + (NEW_CAPSID,)`. Keep the nine `COMPARISON` entries for the
3 &times; 3 comparison and lattice-walk records. Verify that the selected label chains
cover the intended coat in assembly 1.
[build_ccmv.py](../../builders/build_ccmv.py) and [CAPSIDS.md](../../examples/showcase/CAPSIDS.md)

The capsid builder derives the fivefold, twofold and threefold views from the deposited assembly
rotations. `Tour` holds those stops and interpolates the shortest rotation between them, including
the return to fivefold. Its `poses`, `cue` and `starts` share one frame clock for the camera,
turn labels and gallery stops. Edit an individual capsid's selection or appearance in its builder.
[tour.py](../../protein_animator/tour.py)

## Stage a mechanism

Write a `scene(t, protein)` that advances the events in teaching order. Use `rep.Chapter`
to set the duration, description, named SVG stills at particular times and a poster chosen from
those stills. The chapter wrapper fades out and restarts the standalone loop so a forward-only
action such as strand extension always plays forward. Document which poses come from deposits,
which are interpolated and which geometry or timing you authored.
[build_replication_leading.py](../../builders/build_replication_leading.py)

For a continuous film, use `delivery.chapter_schedule` with ordered titles and frame counts.
Use a common frame rate and canvas, and hold each completed scene over its loop restart. Pass
the contiguous PNG sequence starting at `frame_0000.png` to `delivery.encode_chaptered` to
write a chaptered MP4. The replication combiner shows the whole handoff.
[render.py](../../examples/replication/render.py)

## Compare experimental poses

Give one study its own builder. Select corresponding sites on a stable region in each pose and
pass them in matched order to `landmarks.fit` as `moving_anchors` and `fixed_anchors`. Use
`Registration.atoms` for the aligned mobile pose and record the transform and anchor RMSD.
Keep each state's source label and the selections, colors and teaching cues in the builder.
[build_motion_hemoglobin.py](../../builders/build_motion_hemoglobin.py)

Frame the whole structure and the feature of interest in separate panels. Define the main and
inset directions with `study.angles(toward, up)`. Each view keeps its own orientation, scale
and crop across all poses. Place labels and guides using landmarks from the aligned coordinates.
For emphasis during a fixed hold, add a native focus rule for the feature and a `wash` amount
for the rest of the structure. The base and focus exposures share the camera and preserve native
alpha, so the emphasis can change while the coordinates stay fixed.
[study.py](../../protein_animator/study.py), [study_projection.py](../../protein_animator/study_projection.py)

Use the opening question to direct attention to something students can check in the labeled
poses. Supply `Study.interpolate` when the lesson needs an illustrative transition between
matched endpoints. Leave the states as explicit cuts when a change of occupancy, chemistry or
experimental context is the point. `study_delivery.render` handles the prediction, explanation,
return to the opening frame and media. Follow the build and evidence links in the
[motion study teaching guide](../../examples/molecular_motions/README.md).

## Build and check the clip

Run from the checkout root in Bash. Download the inputs using the
[quick start](../../README.md#quick-start) and set `illustrate` to the path of the
[native Rust renderer](../INSTALL.md#native-rust-renderer).

```bash
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Substitute your script path to run the copied recipe. Use the series command for the combined film.
[USAGE.md](../USAGE.md#build-the-replication-series)

For a filtered build, `render_views` verifies and installs `selected.cif`. It conservatively
frames the molecular coordinates and sphere sizes across the whole motion, including the focus
rules in any reveal. The completed build writes the original deposit SHA-256 as `deposit_sha256`
and the renderer input SHA-256 as `source` in `render.json`.

Check scientific interpretation, coordinate fidelity, appearance at teaching size, application
playback and a fresh-process rebuild. Use the replication record as a model for writing down
what you verified. [ANIMATION_GUIDANCE.md](../ANIMATION_GUIDANCE.md) and
[VERIFICATION.md](../../examples/replication/VERIFICATION.md)
