# Write an animation builder

Keep one runnable script per animation in [builders/](../../builders/). Choose the deposit,
atom selection, colors, motion and teaching cues in that script. The shared tools handle
camera sampling, fixed framing, native rendering and media encoding.

## Edit a rotating view

Use `structure.require_component` to get the selected coordinates of a teaching feature.
It raises an error if the selection is empty. Pass those points to `v.face_site` to bring the
feature to the front of the view.

This standalone recipe aims at benzamidine in 3PTB and verifies that the selected atoms include
calcium. Save it as a Python script and run it from the checkout with the command below.
Put specific atom rules first because the native renderer uses the first match.
Edit the offset and swing in degrees, or omit `swing` for a full turn. At 16 fps,
160 views give a ten-second loop. [build_trypsin.py](../../builders/build_trypsin.py)

```python
"""Trypsin and benzamidine (3PTB)."""

import pathlib

import protein_animator.cli
import protein_animator.structures as structures
import protein_animator.views as v


CODE = '3PTB'


def build(binary: pathlib.Path) -> None:
	structure = structures.load(CODE)
	benzamidine = structure.require_component('BEN')
	structure.require_component('CA', element='CA')
	rules = [v.paint(v.ROSE, residue_name='BEN'), v.paint(v.GOLD, residue_name='CA'), v.paint(v.BLUE)]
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
structure = structures.load('1LYZ')
glu35 = structure.require_component('GLU', number=35)
asp52 = structure.require_component('ASP', number=52)
angles = v.face_site(structure.xyz, glu35, asp52)
```

For a new deposit, add its PDB ID to [inputs.txt](../../examples/showcase/inputs.txt) and
follow [INSTALL.md](../INSTALL.md#choose-the-input-set). To include a clip in the offline gallery
and capture previews for the [molecular structures gallery](../animations/STRUCTURES.md),
register its build function, title, group, teaching question and preview settings.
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
bring the full view back at the loop seam. In 1MBN, require that the selected heme includes
iron, then aim toward the whole heme. The gold iron rule precedes the heme color.
Check that the site reads at the peak and on both sides of it.
[build_myoglobin.py](../../builders/build_myoglobin.py)

```python
structure = structures.load('1MBN')
structure.require_component('HEM', element='FE')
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

## Build and check the clip

```bash
source source_me.sh && python3 builders/build_trypsin.py --illustrate "$illustrate"
```

Substitute your script path to run the copied recipe. Use the series command for the combined film.
[USAGE.md](../USAGE.md#build-the-replication-series)

Molecular builds write a `render.json` receipt with the original deposit SHA-256 as
`deposit_sha256` and the renderer input SHA-256 as `source`. For a filtered build,
`source` identifies `selected.cif`.

Check scientific interpretation, coordinate fidelity, appearance at teaching size, application
playback and a fresh-process rebuild. Use the replication record as a model for writing down
what you verified. [ANIMATION_GUIDANCE.md](../ANIMATION_GUIDANCE.md) and
[VERIFICATION.md](../../examples/replication/VERIFICATION.md)
