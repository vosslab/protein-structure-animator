# Icosahedral virus capsids

[Animation highlights](../../README.md#animation-highlights) | [DNA replication](REPLICATION.md) | **Virus capsids** |
[Molecular structures](STRUCTURES.md) | [Molecular machines](MACHINES.md) | [Molecular motions](MOTIONS.md)

Watch the camera orbit fixed coat models from the Protein Data Bank. Keep your eyes on the
center of each shell as the camera pauses at a **fivefold vertex**, a **twofold edge midpoint**
and a **threefold face center**, then returns to the vertex. Count the repeats at each stop.
Each panel has its own scale.

The nine tours run in order of increasing triangulation number. In the first six,
*T* gives the coat positions per symmetry repeat, with 60 repeats in all. In the last three,
*pseudo-T* describes lattice geometry. Three protein chains with two jelly-roll domains
each contribute six lattice positions at a six-neighbor site. Choose an image to open its
full WebP loop or use the still link to study its opening view.

## One to four positions per repeat

Find the fivefold vertex in the single-color STMV coat, then see how green in CCMV and coral
in Nudaurelia help you follow the same five-part pattern.

<table width="100%">
  <tr>
    <th scope="col" width="33%" align="center">Satellite tobacco mosaic virus<br>1A34 &middot; <i>T</i> = 1<br>Class I &middot; (1, 0) &middot; 60 positions</th>
    <th scope="col" width="33%" align="center">Cowpea chlorotic mottle virus<br>1CWP &middot; <i>T</i> = 3<br>Class II &middot; (1, 1) &middot; 180 positions</th>
    <th scope="col" width="33%" align="center">Nudaurelia omega virus<br>1OHF &middot; <i>T</i> = 4<br>Class I &middot; (2, 0) &middot; 240 positions</th>
  </tr>
  <tr>
    <td align="center">
      <a href="capsids/T01_STMV_1A34_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/T01_STMV_1A34_poster.webp">
          <img src="capsids/T01_STMV_1A34_demo.webp" width="100%"
            alt="Five salmon-colored STMV coat copies surround a small opening at the vertex">
        </picture>
      </a><br><a href="capsids/T01_STMV_1A34_poster.webp">STMV still</a>
      &middot; <a href="../../builders/build_stmv.py">STMV builder</a>
    </td>
    <td align="center">
      <a href="capsids/T03_CCMV_1CWP_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/T03_CCMV_1CWP_poster.webp">
          <img src="capsids/T03_CCMV_1CWP_demo.webp" width="100%"
            alt="Five green coat copies meet at the CCMV vertex, bordered by blue and gold copies">
        </picture>
      </a><br><a href="capsids/T03_CCMV_1CWP_poster.webp">CCMV still</a>
      &middot; <a href="../../builders/build_ccmv.py">CCMV builder</a>
    </td>
    <td align="center">
      <a href="capsids/T04_Nudaurelia_omega_1OHF_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)"
            srcset="capsids/T04_Nudaurelia_omega_1OHF_poster.webp">
          <img src="capsids/T04_Nudaurelia_omega_1OHF_demo.webp" width="100%"
            alt="Five coral coat positions form a ring amid gold, violet and blue patches">
        </picture>
      </a><br><a href="capsids/T04_Nudaurelia_omega_1OHF_poster.webp">Nudaurelia still</a>
      &middot; <a href="../../builders/build_nomega.py">Nudaurelia builder</a>
    </td>
  </tr>
</table>

## Straight and skewed coats

At the twofold stop, trace a path between neighboring fivefold vertices. Douge follows a
straight row. HK97 and the rice dwarf virus outer coat turn left after their longer leg.

<table width="100%">
  <tr>
    <th scope="col" width="33%" align="center">HK97 Head II<br>1OHG &middot; <i>T</i> = 7<br>Class III <i>laevo</i> &middot; (2, 1)<br>420 positions</th>
    <th scope="col" width="33%" align="center">Phage Douge<br>8ZDI &middot; <i>T</i> = 9<br>Class I &middot; (3, 0)<br>540 positions</th>
    <th scope="col" width="33%" align="center">Rice dwarf virus outer coat<br>1UF2 &middot; <i>T</i> = 13<br>Class III <i>laevo</i> &middot; (3, 1)<br>780 positions</th>
  </tr>
  <tr>
    <td align="center">
      <a href="capsids/T07_HK97_1OHG_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/T07_HK97_1OHG_poster.webp">
          <img src="capsids/T07_HK97_1OHG_demo.webp" width="100%"
            alt="A pale blue five-part cluster marks each HK97 vertex among multicolored six-part clusters">
        </picture>
      </a><br><a href="capsids/T07_HK97_1OHG_poster.webp">HK97 still</a>
      &middot; <a href="../../builders/build_hk97.py">HK97 builder</a>
    </td>
    <td align="center">
      <a href="capsids/T09_Douge_8ZDI_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/T09_Douge_8ZDI_poster.webp">
          <img src="capsids/T09_Douge_8ZDI_demo.webp" width="100%"
            alt="Gold five-part clusters mark the Douge vertices on a mostly blue-green shell">
        </picture>
      </a><br><a href="capsids/T09_Douge_8ZDI_poster.webp">Douge still</a>
      &middot; <a href="../../builders/build_douge.py">Douge builder</a>
    </td>
    <td align="center">
      <a href="capsids/T13_Rice_dwarf_1UF2_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/T13_Rice_dwarf_1UF2_poster.webp">
          <img src="capsids/T13_Rice_dwarf_1UF2_demo.webp" width="100%"
            alt="Five purple trimers surround a vertex on the rice dwarf virus outer coat">
        </picture>
      </a><br><a href="capsids/T13_Rice_dwarf_1UF2_poster.webp">Rice dwarf virus still</a>
      &middot; <a href="../../builders/build_rice_dwarf.py">Rice dwarf virus builder</a>
    </td>
  </tr>
</table>

## Trimers on pseudo-T lattices

Compare PM2's gold spikes, Sputnik's rose pentons and STIV's teal turrets. At the threefold stop,
find the trimer centered on Sputnik's face and count the trimers around the center of STIV's face.

<table width="100%">
  <tr>
    <th scope="col" width="33%" align="center">Phage PM2<br>2W0C &middot; pseudo-<i>T</i> = 21<br>Class III <i>dextro</i> &middot; (4, 1)<br>200 P2 trimers &middot; 12 P1 spikes</th>
    <th scope="col" width="33%" align="center">Sputnik virophage<br>3J26 &middot; pseudo-<i>T</i> = 27<br>Class II &middot; (3, 3)<br>260 trimers &middot; 12 pentons</th>
    <th scope="col" width="33%" align="center">Turreted virus STIV<br>3J31 &middot; pseudo-<i>T</i> = 31<br>Class III <i>dextro</i> &middot; (5, 1)<br>300 trimers &middot; 12 turrets</th>
  </tr>
  <tr>
    <td align="center">
      <a href="capsids/pT21_PM2_2W0C_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/pT21_PM2_2W0C_poster.webp">
          <img src="capsids/pT21_PM2_2W0C_demo.webp" width="100%"
            alt="Gold spikes rise at the PM2 vertices above blue, mint and pink trimers">
        </picture>
      </a><br><a href="capsids/pT21_PM2_2W0C_poster.webp">PM2 still</a>
      &middot; <a href="../../builders/build_pm2.py">PM2 builder</a>
    </td>
    <td align="center">
      <a href="capsids/pT27_Sputnik_3J26_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/pT27_Sputnik_3J26_poster.webp">
          <img src="capsids/pT27_Sputnik_3J26_demo.webp" width="100%"
            alt="Rose pentons mark the Sputnik vertices amid green, blue and yellow trimers">
        </picture>
      </a><br><a href="capsids/pT27_Sputnik_3J26_poster.webp">Sputnik still</a>
      &middot; <a href="../../builders/build_sputnik.py">Sputnik builder</a>
    </td>
    <td align="center">
      <a href="capsids/pT31_STIV_3J31_demo.webp">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="capsids/pT31_STIV_3J31_poster.webp">
          <img src="capsids/pT31_STIV_3J31_demo.webp" width="100%"
            alt="Teal STIV turrets rise from mint bases above pink, gold and purple trimers">
        </picture>
      </a><br><a href="capsids/pT31_STIV_3J31_poster.webp">STIV still</a>
      &middot; <a href="../../builders/build_stiv.py">STIV builder</a>
    </td>
  </tr>
</table>

## Watch all nine in sync

The 12-second loop lines up the fivefold, twofold and threefold holds. The step diagrams
show the grid walk between neighboring vertices. Class I follows one direction, Class II
takes equal steps in two directions, and Class III takes unequal nonzero steps. From outside
a Class III coat, follow the longer leg first and turn left for *laevo* or right for *dextro*.

<a href="capsids/capsid_comparison_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="capsids/capsid_comparison_poster.webp">
    <img src="capsids/capsid_comparison_demo.webp" width="900"
      alt="Nine coats turn together through matching symmetry views with triangulation numbers, classes and colored lattice step diagrams beside each coat">
  </picture>
</a>

[Comparison still](capsids/capsid_comparison_poster.webp) &middot;
[Comparison builder](../../builders/build_capsid_comparison.py)

## Explore and build

- Explore more experimental structures and ideal lattices in the
  [virus capsid atlas](../VIRUS_CAPSIDS.md).
- [Trace the nine walks](../VIRUS_CAPSIDS.md#trace-the-lattice-walks) or
  [compare left-handed HK97 and right-handed SV40](../figures/capsid_handedness.webp).
- Use the [symmetry teaching notes](../../examples/showcase/CAPSIDS.md#follow-the-symmetry-axes)
  and [coat selections](../../examples/showcase/CAPSIDS.md#read-the-modeled-shells) to see
  which landmarks and protein chains each tour shows.
- Follow the [build guide](../../examples/showcase/CAPSIDS.md#build-the-comparison) to render the
  clips and use symmetry controls in the offline gallery.
- See the [verification record](../../examples/showcase/CAPSID_VERIFICATION.md) for coordinate,
  media and replay checks.
