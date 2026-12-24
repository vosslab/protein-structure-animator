# Replication animation series ledger

## Outcome

Deliver seven connected, protein-centered DNA replication animations. The working
sequence starts with origin loading and ends with unlinked daughter chromosomes.
The chapter order is the team's interpretation of the request and is implemented
in [render.py](../../../examples/replication/render.py).

1. Origin opening and helicase loading
2. Helicase and gyrase at a fork
3. Single-strand protection and RNA priming
4. Clamp loading and leading-strand synthesis
5. Lagging-strand synthesis and Okazaki fragments
6. Primer replacement and ligation
7. Fork convergence and chromosome separation

Each chapter has one builder, editable stills, a standalone SVG loop, MP4, WebP,
GIF, README assets, an input-to-media record, and supporting teaching notes.

## Settled implementation

### Shared contract

D1 is approved. [replication.py](../../../protein_animator/replication.py) owns
native-pose export, source and renderer hashing, still selection, replay timing,
and delivery. [replication_proteins.py](../../../protein_animator/replication_proteins.py)
owns one named pose for each selected structure, including author chains, an
optional deposited assembly, pivot, camera, colors, and drawing radius.
[synthesis.py](../../../protein_animator/synthesis.py) owns reusable DNA and RNA
geometry. Each [builder](../../../builders/) owns its chapter's lesson and timing.

The standalone loops fade through a one-second replay seam. The chaptered movie
holds each final completed frame through that second, then cuts to the next
chapter. It is made directly from PNG frames by
[render.py](../../../examples/replication/render.py), which adds seekable chapters.

### Structure preparation

The source manifest retains the original five first-chapter deposits and adds
eight distinct RCSB inputs for chapters 3 through 7. All current input hashes
match [inputs.sha256](../../../examples/showcase/inputs.sha256). The detailed
selection, omissions, constructs, and authored-staging boundary are recorded in
[STRUCTURES.md](../../../examples/replication/STRUCTURES.md).

### Design observations

- The shared still-name guard exposed an SSB still filename that would have
  overwritten the native SSB SVG. The still is now named `ssb_bound.svg`.
- Pilot views exposed early primase and polymerase registration problems. The
  builders now attach them to the relevant template or growing 3-prime end.
- A two-chapter movie experiment produced one H.264 video stream with an exact
  18-second origin boundary. It also confirmed that holding the completed state
  prevents a loop restart from flashing before the next chapter.

## Workstream status

| Workstream | State | Evidence and next action | Owner |
| --- | --- | --- | --- |
| Seven builders | implemented, visual revisions active | All seven builders exist. Recent pilot sheets identified final composition fixes in chapters 3 through 7. Re-run the affected pilot sheets after those edits. | manager and builder owners |
| Protein sources | prepared, source review active | Eight new source hashes match the manifest. Source selection review is correcting any remaining wording in [STRUCTURES.md](../../../examples/replication/STRUCTURES.md). | source reviewer |
| Shared drawing and export | implemented, quality review active | Core specification review accepts the contract. Quality review is checking geometry and export details before the full build. | core reviewers |
| README and teaching notes | drafted, link targets active | The README gallery and chapter guide are being completed against generated preview assets. | documentation owners |
| Chaptered movie | implemented, final encode pending | The two-chapter experiment passed. Encode all seven chapters after the final 2,080-frame build. | manager |
| Delivery verification | pending final media | Run XML, projection, hash, decode, browser restart, and isolated Impress replay checks after the final render. | manager |
| Integration review | pending final media | Use a fresh reviewer after individual quality checks and delivery evidence are complete. | manager |

## Remaining acceptance work

- Render all seven builders serially in fresh processes and retain their source,
  renderer, native-pose, and still records.
- Generate seven checked-in README preview pairs and inspect them at teaching size.
- Build and decode the seven-chapter movie, including its chapter boundaries.
- Run the ignored browser and isolated LibreOffice restart checks on final media.
- Resolve remaining source-review and documentation wording corrections.
- Run the repository suite, final link checks, and a fresh integration review.
- Record final evidence and unresolved limits in the delivery record. The manager
  owns that closeout work.

## Evidence boundaries

Scientific interpretation, coordinate handoff, visual acceptance, media
decodability, application playback, and fresh-process reproduction remain
separate evidence. No workstream is complete until its applicable evidence has
been rerun on the final media.
