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

The download scripts use `curl` and `shasum`. Install FFmpeg with the `libx264`,
`libwebp_anim` and GIF encoders for the classroom media. You can check the installed
encoders with `ffmpeg -hide_banner -encoders`.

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
The [gallery previews](../README.md#twelve-structures-in-motion) use the build whose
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

## Choose the input set

Both downloaders keep original structures in `output/inputs/` and check SHA-256 hashes.
The commands serve different examples.

- For the 21 gallery builders, seven bacterial replication chapters, type IB companion and
  optional capsid geometry illustration, run `bash examples/showcase/download_inputs.sh`.
  It fetches missing files and checks every entry in
  [inputs.sha256](../examples/showcase/inputs.sha256). Continue to [USAGE.md](USAGE.md).
- For GroEL, ATP synthase, hexokinase or 3N0G, run `bash examples/download_inputs.sh`
  on first setup. It downloads all seven files again on every run. To verify an existing
  set without replacing it, run `shasum -a 256 -c examples/input_hashes.sha256`.

If a hash differs, preserve the file and review the deposit and selected atoms before
changing the recorded hash.

The classroom [inputs.sha256](../examples/showcase/inputs.sha256) manifest lists 40 mmCIF
files. The gallery uses 12 original classroom structures and nine capsid deposits. Replication
uses 18 files, including paired endpoints and the Top1 comparison. The optional handedness
illustration in [VIRUS_CAPSIDS.md](VIRUS_CAPSIDS.md) uses the SV40 deposit (1SVA) alongside the
HK97 deposit from the gallery. The capsid tours need only the deposited coordinate files.
Builders write generated structures and motion samples under `output/`.
[input_hashes.sha256](../examples/input_hashes.sha256) separately lists seven original inputs.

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
