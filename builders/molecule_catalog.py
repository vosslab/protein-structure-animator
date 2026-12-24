"""Order the molecular builds, showcase cards and gallery preview settings."""

import pathlib
import dataclasses
import collections.abc

import builders.build_collagen as build_collagen
import builders.build_crambin as build_crambin
import builders.build_dna as build_dna
import builders.build_gfp as build_gfp
import builders.build_hemoglobin as build_hemoglobin
import builders.build_isomerase as build_isomerase
import builders.build_lysozyme as build_lysozyme
import builders.build_myoglobin as build_myoglobin
import builders.build_nucleosome as build_nucleosome
import builders.build_trna as build_trna
import builders.build_trypsin as build_trypsin
import builders.build_ubiquitin as build_ubiquitin
import protein_animator.structures as structures


@dataclasses.dataclass(frozen=True)
class Molecule:
	"""A classroom build with its card and sampled gallery preview."""

	build: collections.abc.Callable[[pathlib.Path], None]
	code: str
	title: str
	group: str
	question: str
	preview_stem: str
	preview_sample: int
	direct: bool = False

	@property
	def output_directory(self) -> pathlib.Path:
		"""Use the same directory as the builder."""
		directory = structures.output_directory(self.code, direct=self.direct)
		return directory


MOLECULES = (
	Molecule(build_hemoglobin.build, build_hemoglobin.CODE, 'Hemoglobin', 'Assembly',
		'Follow the two blue alpha chains and two gold beta chains. Where can you see the burgundy hemes?',
		'hemoglobin', 38, direct=build_hemoglobin.DIRECT),
	Molecule(build_collagen.build, build_collagen.CODE, 'Collagen-like peptide', 'Assembly',
		'Trace one chain through the triple helix. Where do the pink hydroxyprolines cluster?',
		'collagen', 75, direct=build_collagen.DIRECT),
	Molecule(build_isomerase.build, build_isomerase.CODE, 'Triose phosphate isomerase', 'Assembly',
		'The identical subunits fade in turn. Where does one fit into the other?',
		'isomerase', 14),
	Molecule(build_trypsin.build, build_trypsin.CODE, 'Trypsin', 'Binding sites',
		'How deeply does pink benzamidine sit in the pocket? A gold calcium ion is mostly hidden.',
		'trypsin', 0),
	Molecule(build_lysozyme.build, build_lysozyme.CODE, 'Lysozyme', 'Binding sites',
		'Find pink Glu35 and gold Asp52. What shape does the surrounding surface make?',
		'lysozyme', 23),
	Molecule(build_myoglobin.build, build_myoglobin.CODE, 'Myoglobin', 'Binding sites',
		'Watch the outer protein fade. Where is the gold iron atom in the burgundy heme?',
		'myoglobin', 35),
	Molecule(build_dna.build, build_dna.CODE, 'B-DNA', 'DNA & RNA',
		'The pink band follows base pairs. Which two strands contribute to each pair?',
		'dna', 37),
	Molecule(build_nucleosome.build, build_nucleosome.CODE, 'Nucleosome', 'DNA & RNA',
		'Watch the orange and gold DNA tip into profile. How many wraps can you see?',
		'nucleosome', 10),
	Molecule(build_trna.build, build_trna.CODE, 'Phenylalanine tRNA', 'DNA & RNA',
		'Find the pink anticodon and the gold CCA end. How far apart are they in the folded RNA?',
		'trna', 0),
	Molecule(build_ubiquitin.build, build_ubiquitin.CODE, 'Ubiquitin', 'Single chains',
		'Teal follows the sequence. Where does the gold tail, residues 71 to 76, leave the fold?',
		'ubiquitin', 20),
	Molecule(build_gfp.build, build_gfp.CODE, 'Green fluorescent protein', 'Single chains',
		'As the green barrel fades, where are the pink residues 65 to 67?',
		'gfp', 40),
	Molecule(build_crambin.build, build_crambin.CODE, 'Crambin', 'Single chains',
		'Each disulfide pair has its own color. Which pairs look like one sphere from some angles?',
		'crambin', 10),
)
