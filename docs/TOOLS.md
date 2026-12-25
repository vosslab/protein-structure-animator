# Molecular animation tools

For the classroom collection, start with [INSTALL.md](INSTALL.md) and [USAGE.md](USAGE.md).
To write a builder, start with [ANIMATION_BUILDERS.md](tools/ANIMATION_BUILDERS.md).
Choose other tools according to the representation and the motion you want to teach.

| Goal | Tool guide | Example |
| --- | --- | --- |
| Combine drawn DNA with reviewed protein poses | [Rust SVG](tools/OXILLUSTRATE.md#vector-illustrations) | [Replication series](../examples/replication/README.md) |
| Teach type II backbone passage or type IB nick-and-swivel | [Rust SVG](tools/OXILLUSTRATE.md#vector-illustrations) | [Replication mechanisms](../examples/replication/README.md) |
| Illustrate registered endpoint or authored hinge motion | [USAGE.md](USAGE.md#build-the-replication-series) | [Replication series](../examples/replication/README.md) |
| Compare experimental conformations in a fixed overview and close-up | [Animation builder recipe](tools/ANIMATION_BUILDERS.md#compare-experimental-poses) | [Molecular motion studies](animations/MOTIONS.md) |
| Find a documented conformational change and candidate PDB endpoints | [MOLMOVDB.md](tools/MOLMOVDB.md) | [Taq polymerase](tools/MOLMOVDB.md#taq-polymerase) |
| Turn a structure, trace a sequence or reveal a buried group | [OXILLUSTRATE.md](tools/OXILLUSTRATE.md) | [Molecular structures](animations/STRUCTURES.md) |
| Compare symmetry axes and lattice classes across nine capsids | [OXILLUSTRATE.md](tools/OXILLUSTRATE.md#capsid-symmetry-tours) | [Virus capsid tours](animations/CAPSIDS.md) |
| Show a complete assembly at two speeds | [OXILLUSTRATE.md](tools/OXILLUSTRATE.md) | [groel_rotation/README.md](../examples/groel_rotation/README.md) |
| Turn a rotor inside a stationary cutaway | [OXILLUSTRATE.md](tools/OXILLUSTRATE.md) | [atp_synthase_motor/README.md](../examples/atp_synthase_motor/README.md) |
| Interpolate aligned structures and render a smooth surface | [CHIMERAX.md](tools/CHIMERAX.md) and [MOLSTAR.md](tools/MOLSTAR.md) | [hexokinase_closure/README.md](../examples/hexokinase_closure/README.md) |
| Compare native spheres, a Mol* surface and the original Fortran illustration | [ILLUSTRATE.md](tools/ILLUSTRATE.md) | [appearance_3n0g/README.md](../examples/appearance_3n0g/README.md) |
| Check PNGs or encode a loop | [MEDIA.md](tools/MEDIA.md) | [tools/encode_loop.py](../tools/encode_loop.py) |

The Rust CLI renders individual Goodsell-style frames. Python controls the sequence.
Mol* provides smooth surfaces and editable browser views. The examples use each tool's
native settings. [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) describes the functions
shared by the classroom builders and GroEL.

The replication coordinate-motion helper uses SciPy for proper rotations, interpolation and
neighbor searches. The capsid tours also use SciPy for camera rotations and interpolation.
The requirement is `scipy>=1.11`. The replication tests used 1.18.1.

## Verification records

See [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) for what to check before teaching
with a clip. Each example records its own scientific interpretation and limits.

- [Replication series](../examples/replication/README.md) identifies seven bacterial lessons and
  the separate type IB companion. It links the structure record. Run the evidence checks in
  [ANIMATION_GUIDANCE.md](ANIMATION_GUIDANCE.md) after a fresh delivery build.
- [Molecular motion verification](../examples/molecular_motions/VERIFICATION.md) records
  checks of the ten studies and their chaptered reel. The
  [structure record](../examples/molecular_motions/STRUCTURES.md) documents the selections and fits.
- [examples/showcase/README.md](../examples/showcase/README.md#verification-on-2026-12-23)
  records selections, visibility, decoding, browser and Impress playback and sampled fresh renders
  for the original twelve clips.
- [oxillustrate_integration.md](active_plans/workstreams/oxillustrate_integration.md)
  covers the original 3N0G still and GroEL turn.
- [atp_synthase_alpha.md](active_plans/workstreams/atp_synthase_alpha.md) records the
  authored motor, transparent sources and [machine previews](animations/MACHINES.md) for the
  [accepted plan](archive/atp_synthase_alpha.md).
- [toolbox_verification.md](active_plans/reports/toolbox_verification.md) preserves
  the earlier Mol* and Fortran results.
