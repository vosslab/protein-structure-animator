# Replication motion refinement

## Purpose

- Refine the seven bacterial replication chapters and the human Top1 companion so protein
  structures have a clear, scientifically bounded motion where the evidence supports it.
- Keep this active ledger separate from completed-series evidence in
  [replication_series.md](replication_series.md).
- Keep scientific interpretation, coordinate fidelity, visual quality, playback, and
  fresh-process reproduction as separate evidence.

## Current execution state

- MolMovDB supplied historical precedent for moving individual subunits; it is not a required
  service or production dependency.
- Three same-species deposited endpoint pairs are selected: 6QEL to 6QEM for helicase loading,
  8VAL to 8VAQ for clamp loading, and 5FKU to 5FKV for lagging-strand Pol III. 8VAL replaces
  8VAM because 8VAM lacks a complete beta subunit G.
- Each deposited pair uses proper registration, domain-aware restrained C-alpha interpolation,
  and only its experimental endpoints as evidence. Intermediate frames and playback timing do
  not claim a pathway, steric validity, or molecular rate.
- 6RKS gyrase and 4I3H Topo IV have no paired deposited poses selected for this teaching action.
  Their two halves use an authored rigid hinge around the exit-side contact.
- Direct straight interpolation produced clashes during pilots. The current restrained path is
  selected for the three deposited pairs.
- Five motion calls are implemented in the shared pose catalog: three endpoint pairs and two
  rigid hinges. Camera-sheet pilots are retained under ignored `output/motion_qa/pilot/`.
- Three-dimensional rigid docking of SSB, primase, Pol I, LigA, and Top1 remains in progress.
  It is authored scene staging, not a measured association trajectory.
- No serial production render, media replacement, verification result, playback result, or
  fresh-process reproduction result is claimed by this ledger.

## Evidence tasks and code ownership

| Task | State | Actual implementation owner |
| --- | --- | --- |
| `motion_sites` | Implemented | [motion_sites.py](../../../protein_animator/motion_sites.py) reads and writes selected C-alpha identities. |
| `motion_prepare` | Implemented | [motion.py](../../../protein_animator/motion.py) registers pairs and records endpoint or hinge provenance. |
| `motion_morph` | Implemented | [morph.py](../../../protein_animator/morph.py) supplies groupwise restrained C-alpha interpolation. |
| `motion_catalog` | Implemented | [replication_proteins.py](../../../protein_animator/replication_proteins.py) selects the three pairs and two hinges. |
| `motion_renderer` | Implemented; render evidence pending | [replication.py](../../../protein_animator/replication.py), [views.py](../../../protein_animator/views.py), and [svg.py](../../../protein_animator/svg.py) hand frames to the native SVG renderer. |
| `motion_gate_scenes` | Implemented; scene review pending | [build_replication_fork.py](../../../builders/build_replication_fork.py), [build_replication_termination.py](../../../builders/build_replication_termination.py), [gyrase.py](../../../protein_animator/gyrase.py), and [type_ii_gate.py](../../../protein_animator/type_ii_gate.py). |
| `motion_loading_scenes` | Implemented; scene review pending | [build_replication_origin.py](../../../builders/build_replication_origin.py) and [build_replication_leading.py](../../../builders/build_replication_leading.py). |
| `motion_lagging_scene` | Implemented; scene review pending | [build_replication_lagging.py](../../../builders/build_replication_lagging.py). |
| `motion_priming_scene` | Docking work in progress | [build_replication_priming.py](../../../builders/build_replication_priming.py). |
| `motion_maturation_scene` | Docking work in progress | [build_replication_maturation.py](../../../builders/build_replication_maturation.py). |
| `motion_top1_scene` | Docking work in progress | [build_replication_top1.py](../../../builders/build_replication_top1.py). |

## Pending checks and delivery

1. Inspect the selected inputs, omissions, chain identity, endpoint registration, generated
   C-alpha frames, ligand treatment, and camera determinant before accepting the motion source.
2. Complete the remaining docking scenes, then perform a fresh specification review before
   quality review and final integration review.
3. Render graphics serially on this Mac. Inspect representative frames and full playback at
   teaching size, including visibility, clashes, framing, and labels.
4. Re-render each affected individual delivery, chaptered bacterial film, README loop, and README
   poster. Preserve the existing structural inputs and keep generated structures and media in
   `output/`.
5. Record independent scientific, coordinate-fidelity, visual-quality, codec-decode, browser and
   native-application playback, and fresh-process reproduction evidence in the source and
   verification documents: [README.md](../../../examples/replication/README.md),
   [VERIFICATION.md](../../../examples/replication/VERIFICATION.md), and
   [TYPE_IB.md](../../../examples/replication/TYPE_IB.md).
6. Keep incomplete checks open. The manager performs the final review and separate closeout.
