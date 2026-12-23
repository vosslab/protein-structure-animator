# Follow one chain

BIOL 301 Lecture 4 pairs a compact tetramer with a long triple helix. Biochemistry Lecture 3e
introduces the tetramer and Lecture 7c returns to its hemes. Pause the comparison, pick one color
and predict where it will reappear. Each model turns rigidly in 15 seconds at 20 fps. The two
views have independent scales. Neither shows assembly, oxygen binding or conformational change.

## Molecular selections

Both original mmCIF files specify assembly 1 by identity. The renderer reads them directly.
The script checks the exact input hashes before applying the reviewed selections. Neither record
lists alternate atom positions or flagged mutations. Missing coordinates stay missing.

- [Human deoxyhemoglobin, 2HHB](https://www.rcsb.org/structure/2HHB) has alpha chains A and C
  (blue, 141 residues each) and beta chains B and D (gold, 146 each). Keep 4,384 protein atoms
  and all four burgundy hemes (172 atoms), all at unit occupancy. Omit 221 waters and two
  partial phosphate groups with unmodeled oxygens. The protein hides parts of the hemes.
- [Collagen-like peptide, 1BKV](https://www.rcsb.org/structure/1BKV) has three copies of a
  30-residue model sequence. Pro1 of chain A lacks coordinates. Keep all 563 peptide atoms,
  including 168 hydroxyproline atoms recorded as HETATM and the 12 peptide atoms at occupancy
  0.8. Omit 111 waters and 18 acetate atoms, including two incomplete acetate groups.
  The long principal axis sets the rotation axis. This is a short peptide, not a fibril.

## Render the pair

Use the [native build instructions](../../docs/tools/OXILLUSTRATE.md) and FFmpeg. Adjust the
binary path for your checkout. From the repository root run

```bash
mkdir -p output/inputs
curl -fL https://files.rcsb.org/download/1BKV.cif -o output/inputs/1BKV.cif
curl -fL https://files.rcsb.org/download/2HHB.cif -o output/inputs/2HHB.cif
source source_me.sh && python3 builders/build_hemoglobin.py \
  --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
source source_me.sh && python3 builders/build_collagen.py \
  --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
cp examples/quaternary/index.html output/quaternary/
```

Open `output/quaternary/index.html`. Each PDB directory holds native scenes, crop metadata,
RGBA frames, a poster, transparent WebP, white MP4 and GIF, and a render record. One fixed
origin and scale per structure, proper rotations and a single padded crop preserve registration.
