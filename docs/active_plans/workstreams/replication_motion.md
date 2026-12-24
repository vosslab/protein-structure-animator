# Replication motion refinement

## Purpose

- Refine the seven bacterial replication chapters and separate human Top1 companion with clear,
  scientifically bounded protein motion.
- Keep this active execution ledger separate from completed-series evidence in
  [replication_series.md](replication_series.md).
- Keep scientific interpretation, coordinate fidelity, visual quality, playback, and
  fresh-process reproduction as separate evidence.

## Accepted scope

- Five deposited endpoint pairs use registered C-alpha interpolation. They cover DnaB-DnaC loading
  `6QEL` to `6QEM`, SSB `4MZ9` to `1EYG`, clamp loading `8VAL` to `8VAQ`, Pol III `5FKU` to
  `5FKV`, and Pol I `8OO6` to `8OOY`.
- Three explanatory motions use authored rigid hinges. They cover gyrase `6RKS` chains A/B, Topo
  IV `4I3H` chain B, and the human Top1 `1A31` light cap at chain A residues 215-433. These
  teaching stages carry no measured trajectory or kinetics claim.
- DnaG, Pol I, and LigA use secondary staged turns at a shared teaching anchor. Pol I retains its
  separate `8OO6`-to-`8OOY` registered endpoint transition.
- The seven bacterial chapters form the 112-second film. Human Top1 remains a separate type IB
  comparison. An eight-shot 40-second close-up reel supplements the chapter deliveries.

## Integrated implementation

- Pair preparation uses Kabsch registration, chain and label-sequence correspondence,
  domain-aware restrained C-alpha interpolation, and retained author residue numbers and insertion
  codes. Intermediate frames establish neither a pathway, steric validity, nor molecular rate.
- Motion-site selection reads first-model polymer C-alphas, chooses the highest-occupancy alternate
  conformer with a stable lexical tie break, rejects ambiguous identities, and readback-checks
  derived coordinate frames. Deposited labels preserve correspondence across author numbering.
- Scene timing places strand entry before DnaB and clamp closure. Type IIA cleavage, opening,
  passage, and resealing share the native hinge state. Pol III remains through each Okazaki
  extension and completed RNA primers remain visible after polymerase arrival.
- The revised Top1 viewport uses 640 pixels for every pose. All-protein SVG bounds checks correct
  the former clipping. The lagging-strand fragments remain visible at 11.9 seconds and the Pol III
  caption now describes motion toward the clamp.

## Completed work

| Work | Result | Implementation owner |
| --- | --- | --- |
| Motion catalog and source preparation | Verified five deposited pairs, three illustrative hinges, coordinate identity selection, registration, and restrained interpolation. | [replication_proteins.py](../../../protein_animator/replication_proteins.py), [motion.py](../../../protein_animator/motion.py), [motion_sites.py](../../../protein_animator/motion_sites.py), and [morph.py](../../../protein_animator/morph.py) |
| Chapter and companion scenes | Rendered all seven bacterial chapters and the separate Top1 companion. | [build_replication_origin.py](../../../builders/build_replication_origin.py), [build_replication_fork.py](../../../builders/build_replication_fork.py), [build_replication_leading.py](../../../builders/build_replication_leading.py), [build_replication_lagging.py](../../../builders/build_replication_lagging.py), [build_replication_priming.py](../../../builders/build_replication_priming.py), [build_replication_maturation.py](../../../builders/build_replication_maturation.py), [build_replication_termination.py](../../../builders/build_replication_termination.py), and [build_replication_top1.py](../../../builders/build_replication_top1.py) |
| Close-up delivery | Built the 40-second eight-shot reel, transparent WebP loop, poster, and clickable README preview. | [build_replication_closeups.py](../../../builders/build_replication_closeups.py) and [README.md](../../../examples/replication/README.md) |
| Coordinate fidelity | Native C-alpha projections passed for all 482 chapter poses and 488 close-up poses. Camera determinants were +1. | [VERIFICATION.md](../../../examples/replication/VERIFICATION.md) |
| Render and visual review | Automated checks covered all 2,600 chapter RGBA frames and 800 close-up frames. Checked 1,300 sampled SVG groups, 61 poses per close-up, loop transitions, and chapter cuts. Visually inspected 26 stills and the captions. | [VERIFICATION.md](../../../examples/replication/VERIFICATION.md) |
| Encoded delivery | Source comparisons passed on 5,640 frames. Brief macOS headless AVFoundation playback passed for all ten MP4 files. | [VERIFICATION.md](../../../examples/replication/VERIFICATION.md) |
| Reproduction and tests | Independent fresh processes reproduced every rebuilt movie and source artifact exactly on this machine. The full test suite and pyflakes passed. | [VERIFICATION.md](../../../examples/replication/VERIFICATION.md) |

## Active application checks

- Browser playback of the revised artifacts remains untested.
- Uninterrupted windowed Impress playback of the revised artifacts remains untested.
- This record stays active until those application-specific checks are recorded.

## Evidence records

- [README.md](../../../examples/replication/README.md) presents the delivered previews and teaching
  context.
- [STRUCTURES.md](../../../examples/replication/STRUCTURES.md) records structural preparation and
  source provenance.
- [TYPE_IB.md](../../../examples/replication/TYPE_IB.md) records the separate human Top1 comparison.
- [VERIFICATION.md](../../../examples/replication/VERIFICATION.md) holds the detailed scientific,
  fidelity, visual, encoding, playback, and reproduction evidence.
