# Building teaching animations

The [showcase](../examples/showcase/README.md) describes inputs and native dependencies.
From the repository root, run one builder directly, for example

```bash
source source_me.sh && python3 builders/build_trypsin.py \
  --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
```

## Where changes belong

- [builders/](../builders/) contains one runnable script per new animation. Its `build()`
  function owns molecular selection, color, camera, duration and the motion to teach.
- [structures.py](../protein_animator/structures.py) checks source hashes, filters atom rows
  and compares every field after reloading the generated mmCIF. The two direct-input builders
  pass the original deposit to the renderer and omit unwanted residues through native rules.
- [native.py](../protein_animator/native.py) shares rotation math, sphere framing, hashing
  and crop restoration with GroEL. [groel.py](../protein_animator/groel.py) checks that assembly.
- [views.py](../protein_animator/views.py) supplies colors, camera alignment, the per-frame
  orientation, native rendering and a single padded crop over all frames.
- [delivery.py](../protein_animator/delivery.py) calls the independently runnable
  [encoder](../tools/encode_loop.py) through its CLI. Use `--check-only` to check the PNG
  sequence and print its dimensions. Defaults remain 125 frames at 25 fps.
- [cli.py](../protein_animator/cli.py) parses the common renderer argument.
  The [collection command](../examples/showcase/render.py) calls the same builder functions.

To add a molecule, review the original deposit, record the hash and start with the closest
builder. Register the builder in the collection and add its teaching question to the gallery.
Keep the library independent of the builder scripts. Follow the
[animation guidance](ANIMATION_GUIDANCE.md) for scientific and playback checks.
