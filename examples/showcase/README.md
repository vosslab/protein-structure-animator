# Molecules in motion

Use the gallery to ask students what stays hidden in a single view. Filter by topic, pause the
group or enlarge a molecule and scrub through its turn. The structures have independent scales.
All twelve clips change viewpoint only. They show no folding, binding event or measured kinetics.

## Build the gallery

Use the [native renderer](../../docs/tools/OXILLUSTRATE.md), declared Python dependencies
and FFmpeg. Set the renderer path to your local release build. Run from the repository root.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 -m examples.showcase.render \
  --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
```

Open `output/showcase/index.html` in a browser. The [quaternary pair](../quaternary/README.md)
also has its own comparison at `output/quaternary/index.html`. Keep both output directories
together. Each PDB directory contains a transparent WebP, poster, white MP4 and GIF, PNGs,
native settings, bounds and a render record. For one animation, run a
[standalone builder](../../docs/USAGE.md) or append the builder names to the command.

## Teaching questions and selections

BIOL 301 Lectures 2, 4, 18, 20, 21 and 25 inspired the water, structure, DNA packaging,
GFP, tRNA and tagging examples. Biochemistry Lectures 3 and 7 connect subunit structure
with ligand binding. The camera rocks around a selected site for lysozyme, trypsin and
myoglobin. The other nine views make a full turn.

| Builder | Deposited model | What to follow |
| --- | --- | --- |
| hemoglobin | [2HHB](https://www.rcsb.org/structure/2HHB) | Four globins and burgundy hemes |
| collagen | [1BKV](https://www.rcsb.org/structure/1BKV) | Three short peptide chains, including hydroxyproline |
| isomerase | [1TIM](https://www.rcsb.org/structure/1TIM) | Interface of two identical chains in different colors |
| lysozyme | [1LYZ](https://www.rcsb.org/structure/1LYZ) | Glu35 and Asp52 in pink, no substrate |
| trypsin | [3PTB](https://www.rcsb.org/structure/3PTB) | Pink benzamidine in the pocket, gold calcium |
| myoglobin | [1MBN](https://www.rcsb.org/structure/1MBN) | Burgundy heme, deposited OH in gold |
| dna | [1BNA](https://www.rcsb.org/structure/1BNA) | Two strands of a 12-base-pair duplex |
| nucleosome | [1AOI](https://www.rcsb.org/structure/1AOI) | DNA chains I and J around eight histones |
| trna | [1EHZ](https://www.rcsb.org/structure/1EHZ) | Pink 34-36 anticodon and gold 74-76 CCA |
| ubiquitin | [1UBQ](https://www.rcsb.org/structure/1UBQ) | Gold residues 71-76 on a single free chain |
| gfp | [1GFL](https://www.rcsb.org/structure/1GFL) | Outer shape of chain A, green is illustrative |
| crambin | [1CRN](https://www.rcsb.org/structure/1CRN) | Sulfur atoms in gold, including buried sites |

## Coordinate review

See the [pair notes](../quaternary/README.md) for 2HHB and 1BKV. The remaining entries use
assembly 1 with identity operations. Preserve the original sequences and observed coordinates.
No alternate atom locations occur. Select positive occupancy and omit all waters. Read back
the generated mmCIF atom table and compare every field before native rendering.

- 1GFL uses the Q80R construct, chain A alone. Chain B forms a separate assembly. Residues
  231-238 are unobserved in A. The view shows no emission or chromophore chemistry.
- 3PTB omits 86 zero-occupancy atoms. The visible surface reflects the remaining coordinates.
- 1AOI lacks 31 residues across A, B, C and G. Omit six Mn ions. 1EHZ retains modified
  nucleotides and omits six Mg and three Mn ions.
- Keep partial occupancies in the 1UBQ tail (73-76). Sphere size does not encode occupancy.
  The other nine additional models have no flagged mutations. No missing atoms are rebuilt.
