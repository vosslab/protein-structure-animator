# Molecular machines

[Animation highlights](../../README.md#animation-highlights) | [DNA replication](REPLICATION.md) | [Virus capsids](CAPSIDS.md) |
[Molecular structures](STRUCTURES.md) | **Molecular machines** | [Molecular motions](MOTIONS.md)

## What actually moves?

Compare a staged motor, a changing viewpoint and an interpolation between protein shapes.
The GroEL course turn repeats every 20 seconds. The other three previews repeat every five
seconds. Select an image to open its loop, or follow the still link to inspect a single
frame. Browsers set to reduce motion display the still in place of the inline loop.

### ATP synthase motor

How can you tell which part turns inside the fixed housing?

<a href="atp_synthase_motor.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="atp_synthase_motor_poster.webp">
    <img src="atp_synthase_motor.webp" width="360"
      alt="An amber shaft and one amber subunit in the teal ring turn together inside the blue ATP synthase cutaway">
  </picture>
</a>

Follow the amber c-subunit in the membrane ring and the amber shaft above it. They turn
together as a rigid rotor while the camera and blue housing stay fixed. The cutaway exposes
the shaft. At some staged angles the rotor overlaps the frozen catalytic head. The timing
is a presentation choice and the clip leaves the ATP production cycle out of view.

[See the rotor and housing in a still](atp_synthase_motor_poster.webp) |
[Structural source and render recipe](../../examples/atp_synthase_motor/README.md)

### GroEL assembly

Find the seam between the blue and gold rings in the course turn. Follow one blue subunit
and its two neighbors through a complete turn. In the five-second view, choose a warm-colored
subunit and watch for the opening into the folding chamber.

<table width="92%">
  <caption>Two views of the same GroEL assembly</caption>
  <thead>
    <tr>
      <th scope="col" width="50%" align="center">Five-second turn</th>
      <th scope="col" width="50%" align="center">Twenty-second course turn</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center">
        <a href="groel_rotation_alpha.webp">
          <picture>
            <source media="(prefers-reduced-motion: reduce)" srcset="groel_rotation_alpha_poster.webp">
            <img src="groel_rotation_alpha.webp" width="100%"
              alt="Warm-colored subunits form two stacked GroEL rings around an opening into the folding chamber">
          </picture>
        </a>
      </td>
      <td align="center">
        <a href="groel_course_demo.webp">
          <picture>
            <source media="(prefers-reduced-motion: reduce)" srcset="groel_course_poster.webp">
            <img src="groel_course_demo.webp" width="100%"
              alt="One blue and one gold seven-subunit GroEL ring stack around a central chamber on white">
          </picture>
        </a>
      </td>
    </tr>
    <tr>
      <td align="center"><a href="groel_rotation_alpha_poster.webp">Five-second turn still</a></td>
      <td align="center"><a href="groel_course_poster.webp">Blue and gold course still</a></td>
    </tr>
  </tbody>
</table>

Both views circle the same fourteen-subunit 1OEL assembly. The two rings keep their
deposited geometry and their positions relative to each other throughout. The slower
pace gives students more time to track the subunits.

[Structural source and render recipe](../../examples/groel_rotation/README.md) |
[Build the twenty-second gold-and-blue course turn](../../examples/groel_rotation/README.md#twenty-second-course-turn)

### Hexokinase closure

Which features of the glucose pocket change as the lobes come together?

<a href="hexokinase_closure_alpha.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="hexokinase_closure_alpha_poster.webp">
    <img src="hexokinase_closure_alpha.webp" width="360"
      alt="Two translucent blue hexokinase lobes close and reopen, partly hiding the fixed magenta glucose between them">
  </picture>
</a>

Watch the lobes hide more of the magenta glucose as the pocket closes. Mol* displays
interpolated shapes between two experimental protein structures, with glucose held in its
pose from the closed structure throughout. The endpoints help illustrate induced fit.
The in-between shapes and playback speed are presentation choices. Inferring a binding
path or a reaction rate would require separate evidence.

[See the open pocket in a still](hexokinase_closure_alpha_poster.webp) |
[Experimental endpoints and render recipe](../../examples/hexokinase_closure/README.md)

The [capture record](../active_plans/reports/atp_synthase_gallery.md) describes the framing
and timing of the three five-second previews.

## Three views of isoprene synthase

Compare static views of the same 3N0G structure. Which view makes the ligand and magnesium
ions easiest to find? Which makes the outline of the protein easiest to follow?

<p>
  <a href="../../examples/appearance_3n0g/oxillustrate_preview.webp"><img
    src="../../examples/appearance_3n0g/oxillustrate_preview.webp" width="240"
    alt="Rust oxillustrate atom spheres show the blue protein around the ligand and magnesium"></a>
  <a href="../../examples/appearance_3n0g/molstar_spacefill.webp"><img
    src="../../examples/appearance_3n0g/molstar_spacefill.webp" width="240"
    alt="Mol* atom spheres show the same protein and pocket with different shading"></a>
  <a href="../../examples/appearance_3n0g/molstar_surface.webp"><img
    src="../../examples/appearance_3n0g/molstar_surface.webp" width="240"
    alt="Mol* smooth surface shows the shape of the blue protein and the opening of its pocket"></a>
</p>

In order, the views use Rust oxillustrate spheres, Mol* spheres and a Mol*
smooth surface. The [isoprene synthase comparison and recipe](../../examples/appearance_3n0g/README.md)
describes how each view represents the ligand and magnesium.

See more kinds of motion in the
[40-second replication protein reel](REPLICATION.md#watch-the-proteins-move).
Look for a Pol III fragment approaching its clamp, a shifting enzyme loop and a cap that
swings toward the catalytic site.
