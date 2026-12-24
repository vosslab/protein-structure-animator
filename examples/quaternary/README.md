# Follow one chain

BIOL 301 Lecture 4 pairs a compact tetramer with a long triple helix. Biochemistry Lecture 3e
introduces the tetramer and Lecture 7c returns to its hemes. Pause the comparison, pick one color
and predict where it will reappear. Both turns last 15 seconds. Hemoglobin uses 10 fps and
collagen uses 20 fps. The views have independent scales. Neither shows assembly, oxygen
binding or conformational change.
Watch the [two loops](../../docs/animations/STRUCTURES.md#count-the-chains).

## Molecular selections

Both original mmCIF files specify assembly 1 by identity. The renderer reads them directly.
Each builder validates its input before applying the reviewed selections, records the source
hash and checks that the input stayed stable during rendering. Neither inspected record lists
alternate atom positions or flagged mutations. Missing coordinates stay missing.

- [Human deoxyhemoglobin, 2HHB](https://www.rcsb.org/structure/2HHB) has alpha chains A and C
  (blue, 141 residues each) and beta chains B and D (gold, 146 each). Keep 4,384 protein atoms
  and all four burgundy hemes (172 atoms), all at unit occupancy. Omit 221 waters and two
  partial phosphate groups with unmodeled oxygens. The protein hides parts of the hemes.
- [Collagen-like peptide, 1BKV](https://www.rcsb.org/structure/1BKV) has three copies of a
  30-residue model sequence. Pro1 of chain A lacks coordinates. Keep all 563 peptide atoms,
  including 168 hydroxyproline atoms recorded as HETATM and the 12 peptide atoms at occupancy
  0.8. Omit 111 waters and 18 acetate atoms, including two incomplete acetate groups.
  The model turns about its long axis. Pink highlights hydroxyproline halfway through the
  turn. This short model peptide represents a segment of a triple helix.

## Render the pair

Follow [INSTALL.md](../../docs/INSTALL.md) and set `illustrate` to the renderer's path.
The shared downloader fetches missing inputs for the gallery and replication series. These
commands run just [build_hemoglobin.py](../../builders/build_hemoglobin.py) and
[build_collagen.py](../../builders/build_collagen.py) from the repository root.

```bash
bash examples/showcase/download_inputs.sh
source source_me.sh && python3 builders/build_hemoglobin.py --illustrate "$illustrate"
source source_me.sh && python3 builders/build_collagen.py --illustrate "$illustrate"
cp examples/quaternary/index.html output/quaternary/
```

Open `output/quaternary/index.html`. Each PDB directory holds native scenes, crop metadata,
RGBA frames, a poster, transparent WebP, white MP4 and GIF, and a render record. One fixed
origin and scale per structure, proper rotations and a single padded crop preserve registration.

See the [collection verification](../showcase/README.md#verification-on-2026-12-23) for
reproduction and playback evidence. Chrome also played both clips on the comparison page,
held both timestamps when paused and advanced both on resume.
