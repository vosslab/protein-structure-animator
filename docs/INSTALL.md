# Install the animation tools

Run commands from this project's checkout root in Bash. The classroom animations use
Python, the external Rust renderer and FFmpeg. Only the Mol* examples need a browser
for rendering.

## Python and media tools

Use a Git checkout with Git on the path. [source_me.sh](../source_me.sh) sources
`~/.bashrc` and locates the checkout root to make [protein_animator/](../protein_animator/)
importable. Install NumPy, Biopython, Pillow and SciPy in your Python 3 environment. The motion
helpers require `scipy>=1.11`; SciPy 1.18.1 is the tested observation, not a pin.

```bash
source source_me.sh && python3 -m pip install -r pip_requirements.txt
```

The download scripts use `curl`. Install FFmpeg with the `libx264`, `libwebp_anim` and GIF
encoders for the classroom media. You can check them with `ffmpeg -hide_banner -encoders`.

## Native Rust renderer

Use a separate checkout of `goodsell-oxillustrate-rs`. Set `renderer_dir` to its location
and build the release executable with Rust and Cargo.

```bash
renderer_dir=../RUST/goodsell-oxillustrate-rs
cargo build --release --locked --manifest-path "$renderer_dir/Cargo.toml"
illustrate="$renderer_dir/target/release/illustrate"
"$illustrate" --help
```

If you already have the executable, set `illustrate` to its path and skip the build.
The gallery builders use `--metadata` to put each trimmed image back on a fixed canvas.
The [molecular structure previews](animations/STRUCTURES.md) use the build whose
help lists vector as the default style. See [OXILLUSTRATE.md](tools/OXILLUSTRATE.md)
for the scene format.

### SVG tools for capsid labels

Install `rsvg-convert` on your path for either the full classroom gallery or the
capsid-only build. It rasterizes the labels for the synchronized comparison.
On macOS, `brew install librsvg` provides the command.
For the intended label typography, install
[Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next).

```bash
rsvg-convert --version
```

### SVG tools for the replication series

The [replication series](../examples/replication/README.md) uses the same `illustrate` executable.
Check that its help lists SVG output. The [SVG tools above](#svg-tools-for-capsid-labels)
also render the replication drawings and labels for slides.

### Fonts for molecular motion studies

Use `rsvg-convert` for the studies' drawn backdrops. Install Fontconfig and make `fc-match`
available to the builder. On macOS, `brew install librsvg fontconfig` provides both commands.
Install [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next)
for captions and labels, and [Noto Sans](https://github.com/notofonts/latin-greek-cyrillic)
as a fallback for symbols such as the superscript plus in Ca<sup>2+</sup>.
Check the matches after installing the fonts.

```bash
rsvg-convert --version
fc-match -f '%{family}\n' 'Atkinson Hyperlegible Next:style=Regular'
fc-match -f '%{family}\n' 'Atkinson Hyperlegible Next:style=Bold'
fc-match -f '%{family}\n' ':charset=207a'
```

## Choose the input set

The downloaders fetch missing structures from RCSB and preserve local originals in
`output/inputs/`.

- For the 21 gallery builders, seven bacterial replication chapters, type IB companion and
  optional capsid geometry illustration, run `bash examples/showcase/download_inputs.sh`.
  Continue to [USAGE.md](USAGE.md).
- For the ten molecular motion studies, run `bash examples/molecular_motions/download_inputs.sh`.
  The `motions` group fetches the 20 deposits in
  [inputs.txt](../examples/molecular_motions/inputs.txt) and assembly 1 for oxyhemoglobin (2DN1).
  Continue to [USAGE.md](USAGE.md#build-the-molecular-motion-studies).
- For GroEL, ATP synthase, hexokinase or 3N0G, run `bash examples/download_inputs.sh`.
  The seven-file set includes assembly downloads used by the original examples. Its source URLs
  are in [inputs.py](../protein_animator/inputs.py).

The downloaders check the mmCIF entry identity and require finite atom coordinates. For a 1OEL or
8DBU assembly with RCSB's `XXXX` entry ID, the examples downloader checks the original polymer
chain mappings against the accession-bearing companion entry. Builders check the selections
and assemblies they use.

To try a revised deposit, keep the previous file outside the input path and rerun the
appropriate downloader. Review the new input against the builder's teaching selection and
assembly assumptions, then repeat the affected checks. Use the input SHA-256 recorded in the
render receipt to identify the revision used for a specific render.

The classroom [inputs.txt](../examples/showcase/inputs.txt) lists 40 PDB IDs. The gallery uses
12 original classroom structures and nine capsid deposits. Replication
uses 18 files, including paired endpoints and the Top1 comparison. The optional handedness
illustration in [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md) uses the SV40 deposit (1SVA) alongside the
HK97 deposit from the gallery. The capsid tours need only the deposited coordinate files.
Builders write generated structures and motion samples under `output/`.

## Optional Mol* and ChimeraX setup

Install Node.js and npm for the Mol* examples. The setup script installs Playwright
browsers. The renderer uses Chromium.

```bash
npm install
./devel/setup_playwright.sh
```

Hexokinase also uses a separate ChimeraX installation for alignment and interpolation.
Run its preparation script inside ChimeraX. See [CHIMERAX.md](tools/CHIMERAX.md) and
[MOLSTAR.md](tools/MOLSTAR.md) for the handoff and commands.
