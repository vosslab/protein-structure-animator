# Molecular motions

[Animation highlights](../../README.md#animation-highlights) | [DNA replication](REPLICATION.md) |
[Virus capsids](CAPSIDS.md) | [Molecular structures](STRUCTURES.md) |
[Molecular machines](MACHINES.md) | **Molecular motions**

## Watch and predict

One dimer twists as hemoglobin binds oxygen, a capped GroEL chamber gains room, and a
glycosylase removes a base while the DNA strand stays intact. Pick a study, make a prediction,
then check it against the labeled structures.

[Hemoglobin](#hemoglobin) | [GroEL](#groel) | [Uracil-DNA glycosylase](#uracil-dna-glycosylase) |
[Ribosome](#ribosome) | [Nucleosome](#nucleosome) | [Proteasome](#proteasome) |
[Taq polymerase](#taq-polymerase) | [LacI](#laci) | [SERCA](#serca) |
[Adenylate kinase](#adenylate-kinase)

Each preview loops every 15 seconds. Select an image to open its loop. With reduced motion
enabled, the inline image shows a still. For class, use the [chapter times and build
instructions](../../examples/molecular_motions/README.md) for the silent 2:30 MP4 reel.
Pause in the first 3.5 seconds of a chapter to give students time to answer.

Hemoglobin, GroEL, Taq and adenylate kinase hold two experimental poses with an illustrative
interpolation between 6.5 and 9.5 seconds. The other six cut between fixed experimental poses,
with the first cut at 7 seconds. The intervening shapes and timing are teaching choices.
Seven studies start from [MolMovDB reports](../tools/MOLMOVDB.md). The ribosome, nucleosome
and proteasome studies use newer structures from the primary literature. All ten use locally
prepared PDB coordinates.

[Course connections](../ROADMAP.md) | [Structural selections and references](../../examples/molecular_motions/STRUCTURES.md)

### Hemoglobin

When the gold dimer turns against the teal one, which contact opens and which closes?

<a href="motions/hemoglobin_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/hemoglobin_poster.webp">
    <img src="motions/hemoglobin_demo.webp" width="896"
      alt="Teal and gold alpha-beta dimers hold four hemes. The inset marks two contacts across their interface.">
  </picture>
</a>

Use the teal dimer as your reference. In the oxygenated structure, the gold dimer has turned
about 14 degrees. In the inset, Tyr42 and Asp99 separate while Asp94 and Asn102 come together.
The change at the interface helps explain how oxygen binding at one heme can affect affinity
at another. The four oxygen molecules appear in their deposited positions at the oxy hold.

[Still of oxygenated hemoglobin](motions/hemoglobin_poster.webp) |
[Hemoglobin coordinates and contact measurements](../../examples/molecular_motions/STRUCTURES.md#hemoglobin)

### GroEL

Which chamber has more room for its protein client, the open one or the one with the lid?

<a href="motions/groel_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/groel_poster.webp">
    <img src="motions/groel_demo.webp" width="896"
      alt="A side cutaway tracks an orange apical domain. The view from above shows a wider ring opening in the capped pose.">
  </picture>
</a>

Follow the orange apical domain up and out. Look down the ring in the inset, where the cap
is hidden so you can see the wider rim. The tilt makes the GroES-capped chamber roomier.
The uncapped and capped rings coexist in the same structure. The interpolation connects
their shapes.

[Still of the GroES-capped chamber](motions/groel_poster.webp) |
[GroEL coordinates and chamber measurements](../../examples/molecular_motions/STRUCTURES.md#groel)

### Uracil-DNA glycosylase

When DNA binds, do the pocket loops move closer or farther apart?

<a href="motions/udg_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/udg_poster.webp">
    <img src="motions/udg_demo.webp" width="896"
      alt="Two marked loops narrow around DNA. In the product inset, uracil sits apart from the sugar while the DNA backbone remains linked.">
  </picture>
</a>

Watch the Asp145 and His268 loop markers draw closer in the DNA-bound pose. The trapped
substrate analog already sits flipped into the pocket, held to its sugar by a
cleavage-resistant carbon-carbon bond. The last pose comes from a different analog.
Find free uracil above the abasic sugar and follow the backbone links on either side.

In native DNA, which bond must break to free the flipped uracil?

<a href="../figures/uracil_excision.svg">
  <img src="../figures/uracil_excision.svg" width="896"
    alt="In native DNA, uracil flips out of the helix into UDG. Hydrolysis breaks the bond from uracil N1 to sugar C1 prime, leaving the abasic sugar linked to both neighboring phosphates.">
</a>

In native DNA, uracil-DNA glycosylase hydrolyzes the N-glycosidic bond from sugar
C1&#8242; to uracil N1. The sugar stays in the strand. Compare that abasic site with
human type IB topoisomerase, which temporarily nicks one DNA backbone while its bases
remain attached to their sugars.

[Still of the bound products](motions/udg_poster.webp) |
[UDG coordinates and analog chemistry](../../examples/molecular_motions/STRUCTURES.md#uracil-dna-glycosylase) |
[Human Top1 backbone nick](REPLICATION.md#human-top1-comparison)

### Ribosome

When the large subunit turns, which end of the tRNA changes sites?

<a href="motions/ribosome_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/ribosome_poster.webp">
    <img src="motions/ribosome_demo.webp" width="896"
      alt="The tRNA anticodon stays paired to its codon on the small subunit while the pink CCA tip shifts on the large subunit.">
  </picture>
</a>

Use L5 as a marker for the 50S subunit as it turns relative to the 30S. In the close-up,
the anticodon stays paired to the mRNA codon at the 30S P site while the pink CCA tip
moves from P to E on the 50S. That gives the hybrid tRNA its P/E label. Ribosome recycling
factor stabilizes the rotated pose in this comparison.

[Still of the hybrid tRNA pose](motions/ribosome_poster.webp) |
[Ribosome coordinates and tRNA site assignments](../../examples/molecular_motions/STRUCTURES.md#ribosome)

### Nucleosome

When one DNA end peels away, will the nearby histone loop follow it?

<a href="motions/nucleosome_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/nucleosome_poster.webp">
    <img src="motions/nucleosome_demo.webp" width="896"
      alt="One end of the blue DNA duplex lifts away from the histones. The close-up shows the gold H2B loop beside the duplex.">
  </picture>
</a>

Find the end that stays wrapped, then track the opposite end lifting in class 3. Compare
the gold H2B loop between classes 3 and 4. The loop lies closer to the duplex in class 4
while the H2A-H2B dimer as a whole barely shifts. The flexible DNA tip is unresolved in
that last model.

[Still of the H2B loop and DNA](motions/nucleosome_poster.webp) |
[Nucleosome coordinates and cryo-EM classes](../../examples/molecular_motions/STRUCTURES.md#nucleosome)

### Proteasome

What do the pore loops grip, the ubiquitin tag or the protein it marks?

<a href="motions/proteasome_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/proteasome_poster.webp">
    <img src="motions/proteasome_demo.webp" width="896"
      alt="A cutaway reveals a pink protein strand threaded through the ATPase pore. The close-up labels Rpt1, Rpt2 and Rpt4 near the strand.">
  </picture>
</a>

Follow the pink protein strand into the motor. In the first pose, Rpt4 is one of the
loops gripping the strand. In the later pose, Rpt4 sits farther away while Rpt1 and
Rpt2 approach the substrate. The gold ubiquitin sketch shows the separate recognition
tag. The cut skips intermediate states, so it gives no count of translocation steps.

[Still of the later grip pattern](motions/proteasome_poster.webp) |
[Proteasome coordinates and pore-loop measurements](../../examples/molecular_motions/STRUCTURES.md#proteasome)

### Taq polymerase

Which part of Taq moves toward the incoming nucleotide analog?

<a href="motions/taq_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/taq_poster.webp">
    <img src="motions/taq_demo.webp" width="896"
      alt="Pink polymerase fingers close toward the teal palm around gold ddCTP. The inset marks the narrowing gap.">
  </picture>
</a>

Keep the palm in view and follow the pink fingers over the gold ddCTP. In the inset,
the guide between the fingers and the palm shortens. Both structures already contain
the incoming analog, and in both poses it remains separate from the primer.

[Still of the closed fingers](motions/taq_poster.webp) |
[Taq coordinates and nucleotide selection](../../examples/molecular_motions/STRUCTURES.md#taq-polymerase)

### LacI

Where would you look for IPTG, near the operator DNA or deeper in the repressor?

<a href="motions/laci_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/laci_poster.webp">
    <img src="motions/laci_demo.webp" width="896"
      alt="The operator sits at the LacI headpieces in one pose. IPTG sits in the regulatory core in the other pose, where the marked dimer gap is smaller.">
  </picture>
</a>

Locate the headpieces at the operator, then find the IPTG sites in the regulatory core.
The close-up shows a smaller gap between Gln117 and Arg118 across the IPTG-bound dimer.
IPTG reduces operator affinity by binding at a site away from DNA. The headpieces are
unresolved in the IPTG-bound structure.

[Still of the IPTG-bound core](motions/laci_poster.webp) |
[LacI coordinates and ligand locations](../../examples/molecular_motions/STRUCTURES.md#laci)

### SERCA

Which side of the membrane gains access to the transport sites when M4 shifts?

<a href="motions/serca_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/serca_poster.webp">
    <img src="motions/serca_demo.webp" width="896"
      alt="Both views keep the cytosol at the top. The rotated close-up shows orange helix M4 beside two green calcium ions in one pose and violet magnesium near the exit in the other.">
  </picture>
</a>

Both views keep the cytosol at the top. In the overview, follow the rose A, blue N
and teal P domains. In the close-up, Glu309 on orange M4 shifts toward the lumen of
the sarcoplasmic reticulum. The E1 pose shows two green calcium ions. The E2P mimic
shows violet magnesium near the lumen-facing exit.

[Still of the lumen-facing pose](motions/serca_poster.webp) |
[SERCA coordinates and membrane placement](../../examples/molecular_motions/STRUCTURES.md#serca)

### Adenylate kinase

Does one nucleotide-binding domain approach the core, or do both?

<a href="motions/adk_demo.webp">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="motions/adk_poster.webp">
    <img src="motions/adk_demo.webp" width="896"
      alt="The gold ATP-binding lid and teal AMP-binding domain close toward the core, surrounding a pink inhibitor that spans the two sites.">
  </picture>
</a>

Follow both guides in the nucleotide cleft. The gold ATP-binding lid and the teal
AMP-binding domain both move closer to the core. In the closed hold, the pink
bisubstrate inhibitor Ap5A spans the ATP and AMP sites.

[Still of the closed enzyme with Ap5A](motions/adk_poster.webp) |
[Adenylate kinase coordinates and domain measurements](../../examples/molecular_motions/STRUCTURES.md#adenylate-kinase)
