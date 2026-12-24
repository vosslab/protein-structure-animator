# Teach the Top1 swivel

[Watch the 18-second comparison](../../docs/animations/replication_top1_demo.webp).
Use it after the [bacterial fork lesson](../replication_fork/README.md), then open the
[Top1 builder](../../builders/build_replication_top1.py) to connect the picture to its authored
DNA stages.

## Guide student predictions

Pause near 5 seconds. Which backbone has a nick, and which end is free? The teal upper strand has
a free 5&#8242; OH. Top1 holds the matching 3&#8242; phosphate through Tyr723. The blue backbone stays
continuous.

Pause near 9 seconds. Ask students which end can swivel and what stays linked to the enzyme. The
free 5&#8242; OH end rotates around the intact strand while the 3&#8242; phosphate remains held. Pause near
15 seconds. Students should predict the same teal backbone rejoining, with both backbones
continuous. This human type IB example uses one nick and a controlled swivel. The bacterial type
IIA gyrase at the fork uses a two-backbone gate and duplex passage.

Use the turn ruler above the downstream duplex. It starts at four turns, shows the turns spread
out during the swivel, and ends at three. The end-view inset follows the free teal 5&#8242; OH around
the continuous blue backbone. The cap opens only before nicking and after resealing, outside the
cleavage stage.

The editable stills are `nick.svg` at 5 s, `swivel.svg` at 9 s, and `resealed.svg` at 15 s.

## Structure and pose

- The input is `output/inputs/1A31.cif`, downloaded unchanged from the
  [RCSB 1A31 coordinate record](https://files.rcsb.org/download/1A31.cif).
- The retained preview used a file with SHA-256
  `66139f53a302457d64fc604584e330677e6344f415b8b9b72c26a2b3edb4d192`.
  The builder records the hash of the file it uses in `render.json`.
- The deposit is a 2.10-Angstrom X-ray structure of [human reconstituted DNA topoisomerase I in a
  covalent complex with a 22-bp duplex](https://www.rcsb.org/structure/1A31). See Redinbo et al.,
  *Science* 279, 1504-1513 (1998),
  [DOI:10.1126/science.279.5356.1504](https://doi.org/10.1126/science.279.5356.1504).
- Assembly `1` has one protein and two DNA chains. The native protein pose selects author chain A
  and omits DNA. The associated DNA is author chains C and D.
- The fixed camera for every sample selects chain A directly (not an assembled copy), polymer
  C-alpha atoms, proper Euler rotation `[86.4, 7.332, 9.344]`, scale `4.95`, and sphere radius
  `3.7`. Assembly `1` remains a deposit fact. The base catalytic side is orchid, RGB
  `[.64, .23, .79]`. The moving cap is light lavender, RGB `[.8, .5, 1.0]`.

After the viewport fix, native Top1 poses retain a fixed 640 x 640 viewport. The animation places
those native projections in a separate 1280 x 640 composition.

Protein author chain A has 458 modeled residues, 215-626 and 720-765. The deposited construct
covers the core and C-terminal domains. PTR723 is O-phosphotyrosine at the active site. Its
phosphorus is the pose pivot. The CIF `struct_conn` record gives a 1.456-Angstrom bond from DNA C10
C3&#8242; to PTR723 O3P. The native selector uses `chain A`, `kind polymer`, `atom_name CA`. It includes
the PTR723 alpha-carbon coordinate, while this protein-only rendering does not establish that the
alpha carbon is visible. It omits PTR phosphorus and all DNA atoms.

The deposit lists 133 unobserved or zero-occupancy A residues, 140 A side-chain atom entries, and
three C atom entries. It includes 409 waters. Modeled atoms have no alternate-location labels. The
only reduced occupancies, 0.18 to 0.54, are iodine I5 atoms in 5IU DNA and are outside the protein
C-alpha selection. RCSB flags mutations. The sole `_struct_ref_seq_dif` entry records PTR723 as a
modified Tyr723. DNA C is an original synthetic strand. Its deposited cleavage state joins C10
C3&#8242; to PTR723 O3P and leaves C11 with a 5&#8242; terminal O5&#8242; lacking P. The protein pose omits that
deposited DNA. The broken backbone and subsequent relaxation are drawn teaching stages.

## Authored cap motion

The deposited 1A31 coordinates provide the closed reference; `top1-0.000000.cif` is its derived
closed coordinate handoff. Each motion sample is a derived C-alpha-only `top1-<progress>.cif` from
that same closed input, paired with a matching native `top1-<progress>.json` setting and indexed in
the render record. It is not a second experimental structure. The light-lavender cap is author
chain A residues 215 through 433. The stationary orchid catalytic side is A434 through A626 and
A720 through A765; it retains PTR723. The teaching open state applies a +37-degree rigid rotation
to the cap about CA433, at `(16.531, -14.394, 15.182)` Angstrom, around the normalized axis
`(.19690434, .55755123, -.80645230)`. The catalytic side has a zero-degree rotation.

This is a chosen teaching hinge, not a measured open endpoint or an atomistic trajectory. The
closed clamp and its cap/catalytic-lobe organization are relevant to the mechanism, but relaxation
can occur with the clamp held closed; only limited conformational adjustment is supported by that
experiment. The cap opening makes enclosure legible before the nick. It does not assert that Top1
opens by 37 degrees during rotation. [Closed-clamp experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC156254/)
and [open-state simulation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC1888835/) frame those
limits. The latter identifies the Lys369--Glu497 lips contact and a putative cap/subdomain-III
hinge; it does not supply this animation's endpoint.

For the selected C-alpha model, Lys369--Glu497 separation is 7.34 Angstrom in the closed state and
26.09 Angstrom in the fully opened teaching state. Those values describe this rigid illustrative
motion only; they do not establish a measured lip separation or a biological opening amplitude.

## Coordinate handoff

Paired C1&#8242; midpoints from author DNA C residues `i` and D residue `123-i`, for `i = 1..22`, set
the duplex axis. The least-squares 5&#8242;-to-3&#8242; C direction is screen-right after rotation, with
screen projection `(1.00000, -0.00000381)`. The perpendicular from the PTR723 phosphorus to the
projected center of pairs 10 and 11 sets screen-down. The pivot is at screen `(0, 0)`. The paired
midpoint is `(1.93466, 9.43673)` Angstrom relative to it, placing the C cleavage site above the
duplex axis.

The deposited covalent state supplies the protein pose. The drawn nick, swivel, and resealing are
authored staging around the PTR723-phosphorus placement pivot. The cap closes from 1.8 to 3.25 s
before the 3.5-s nick, stays closed through swivel and sealing, then opens from 15.0 to 16.2 s as
the protein releases. The teal-strand nick is visible from 3.5 to 13.6 s. Its free 5&#8242; OH swivels
around the continuous blue strand from 6.2 through 11.6 s, and the teal backbone reseals at
13.6 s. These times, the hinge, and the drawn DNA do not measure a pathway, rate, lip motion, or
swivel kinetics. The [VERIFICATION.md](VERIFICATION.md) record separates coordinate, visual, media,
and application evidence. See its [application results](VERIFICATION.md#applications). Current
browser and windowed Impress playback have not been tested.

The structure has a synthetic 22-bp duplex and a reconstituted construct, so it provides a focused
cleavage-state comparison rather than a replication fork or full cellular context. The
[PDB-101 Topoisomerases overview](https://pdb101.rcsb.org/motm/73) identifies 1A31 as a covalent
intermediate. The [topoisomerase review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8883456/) gives
the broader mechanistic context.

## Rebuild

From the checkout root, download the classroom inputs and build the clip.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_replication_top1.py --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
```

The builder writes editable stills, animation media, native pose settings, and the render record
to `output/replication_top1/`.
