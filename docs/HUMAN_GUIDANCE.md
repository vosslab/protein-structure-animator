# Human guidance

<!-- VENDORED HEADER: START -->
Record the durable guidance Neil Voss states, or approves for preservation here, in his own words:
first person or close paraphrase, one to three lines per bullet. Material he supplies as a source
may inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain
origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).
[PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

- I want a collection of well-documented tools and example workflows that an LLM can combine for
  teaching animations; we do not need to design a perfect or mandatory workflow.
- I want to request animations in natural language and wait for the result, including examples
  such as hexokinase closing around glucose and a spinning GroEL.
- The five-second biochemistry course GroEL turn was too fast; I want its course version to run for
  20 seconds, which is our design choice.
- I like the Janet Iwasa and David Goodsell appearance and want to achieve it with free,
  open-source tools.
- I find Blender powerful, but it can be unstable enough to require a reboot on my Mac.
- Never pin dependency versions. Use current releases and open-ended `>=` minimums.

- I want agent-created `__pycache__` directories visible to Git, so cache evidence remains
  detectable.
- I want each independent task assigned to a fresh subagent so it begins without stale context.

- For the README motion preview, use animated WebP instead of GIF.
- I want actual transparency in animated WebP, with tighter framing around each protein.
- I prefer WebP at quality 95 (`-q 95`) over lossless WebP. Quality 90 is fine too.
- I approved the ATP synthase motor proposal: a fixed camera, rotor moving against stator,
  membrane context, a shaft-revealing cutaway, and a few labels.

- Keep the README vibrant with a few verified, looping examples from each animation category.
  Give each category its own page for more examples.
- Not all animations should be square: a phone-style portrait or 16:9 widescreen can suit the
  protein. Use only one aspect per video, with some proteins tall and others wide.

- Use the sibling goodsell-oxillustrate-rs project as our gold standard method and canonical
  renderer for Goodsell figures and animations. Start with stills and GroEL; retain Mol* for
  surfaces and interactive views, and leave the existing hexokinase example unchanged.

- The current hexokinase protein is too transparent to see movement; make it more opaque so
  closure is clearer.

- I want more animations inspired by the BIOL 301 and biochemistry decks in
  `~/djot-slide-builder/`.
- I want a dozen or more animations to show off the repository. Give each animation its own
  builder and put shared functions in a dedicated import package.
- I handle Git and staging myself.
- I approved direct media file moves for this migration. I will stage the changes myself.
- Show the animations directly in the README and category pages using tracked preview files.
  Keep each file under 20 MiB.
- Give each animation a distinct treatment. Consider the improvements in
  `goodsell-oxillustrate-rs`.
- Keep the library and builders in separate folders. The exam-formatting-tools repository is
  a useful example.
- Keep the design simple. Add options, abstractions and permanent tests only for demonstrated
  needs. Keep one-time verification separate and use the permanent test checklist in
  [PYTEST_STYLE.md](PYTEST_STYLE.md).
- Ground checks in actual requirements. Improvements can change output bytes and pixels. Use exact
  bytes, pixels, limits and exhaustive comparisons only when the product needs them or a failure
  demonstrates their value.
- A blocking limit needs a real requirement or demonstrated failure. Treat a run's results as
  observations.
- A different tool version alone should never block working software.
- I trust the LLM to judge animation improvements. Show the finished animation and provide a
  before-and-after comparison when I ask for one.
- I want schematic DNA with helicase and topoisomerase coming in to show the first stage
  of DNA replication. I prefer the Rust renderer's SVG output to its raster output.
- Check the research on how topoisomerase relieves strain as helicase unwinds DNA.
  The timing can differ from the lecture slides.
- Start with paired DNA and keep it paired until helicase arrives. Show topoisomerase
  engaging the DNA so students can see what each enzyme does.
- Make the major and minor grooves easy to see in the replication fork DNA.
- Show origin opening and helicase loading in a separate animation for BIOL 301 Lecture
  18C. Follow the right-hand fork into the helicase and topoisomerase example.
- Make the proteins the focus of both animations. Keep this work in the animation
  repository and leave the lecture slides out of scope.
- Use the pre-production period to improve designs without maintaining legacy
  interfaces. Try small experiments and compare results before settling on a design.
- Complete all seven replication animations in this repository. Make proteins the stars of the
  animations and leave the lecture slides out of scope.
- I want another refinement pass on the videos. Consider molecular motions that make the protein
  structures themselves move, using MolMovDB as a possible reference rather than a required server.
- For topoisomerase teaching, show the nick or backbone break, then show relaxation.
- I want a collection of viruses with different triangulation numbers in the gallery. Use the
  Appion symmetry tour as inspiration for a fivefold, twofold, threefold, fivefold loop.
- I especially like unusual Class II and Class III capsids. Look for examples at T = 12 and
  T = 19 where available, and explain gaps such as T = 23.
- Keep a virus-specific counterpart to Wikipedia's geodesic and Goldberg polyhedra list as
  tracked Markdown under `docs/`.
- Use the [VIPERdb T-number index](https://viperdb.org/TNumber_Index.php) to check what structures
  are available. Skip map-only animations for SIO-2 and N3.
- Put published animation previews and their posters under `docs/animations/`, with a `capsids/`
  subfolder. Use `docs/figures/` for standalone figures and `docs/screenshots/` for actual captures.
- Start each capsid's filename with its triangulation number. Mark pseudo-T examples explicitly
  and include the virus name and PDB ID so downloads are easy to identify.
- Preserve local structural inputs. Accept compatible revisions of the deposits and use checks
  grounded in the structure and the builder's assumptions.
- I want more reusable tools for animation work. Build shared capabilities around tasks the
  examples have in common.
- I want watchable studies for all ten molecular motions on the Gerstein-inspired list, with
  experimental poses and teaching notes.
