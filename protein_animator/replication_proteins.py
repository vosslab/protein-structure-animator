"""Reviewed native protein poses used by the bacterial replication clips."""

import dataclasses

import protein_animator.motion as protein_motion


@dataclasses.dataclass(frozen=True)
class Pose:
	"""One selected deposited subassembly and its arrival-to-bound classroom camera."""

	code: str
	chains: tuple[str, ...]
	colors: list[list[float]]
	pivot: list[float]
	rotation: list[float]
	scale: float
	radius: float
	assembly: str | None = '1'
	# Fraction zero uses the arrival rotation; fraction one is the reviewed bound camera.
	tilt_delta: tuple[float, float, float] = (0, 0, 0)
	# A fixed deposited endpoint or an authored motion from its paired source pose.
	motion: protein_motion.Pair | protein_motion.Hinge | None = None
	accents: tuple[tuple[str, int, int, list[float]], ...] = ()
	# The native projection square. Top1 needs its measured 640-pixel framing.
	viewport_size: int = 520


GOLD = [[1, .59, .10], [1, .79, .22], [.96, .49, .07],
	[1, .71, .12], [1, .56, .05], [1, .85, .29]]

LOADER_COLORS = [[.10, .22, .43], [.16, .31, .56], [.11, .26, .49],
	[.20, .36, .62], [.14, .29, .52], [.96, .42, .09], [1, .60, .15]]
HELICASE_COLORS = GOLD + [[.94, .29, .24], [1, .49, .38], [.82, .18, .22]] * 2
GYRASE_COLORS = [[.61, .40, .87], [.82, .65, 1], [.69, .50, .98], [.48, .31, .85]]

# The beta clamp used for the Pol III handoff is a subset of the same deposited
# complex. Sharing its camera and primer-end pivot keeps the handoff registered.
POL3_POSE = Pose('5FKW', tuple('ABCD'), [[.10, .63, .42], [.96, .42, .09],
	[1, .60, .15], [.20, .50, .32]], [121.1, 87.8, 145.5], [-120, -30, 30],
	2.0, 3.7)

POL1_POSE = Pose('8OOY', ('A',), [[.78, .42, .10]], [108.3, 112.6, 93.7],
	[-156, -30, 0], 3.2, 4.1, '1', (36, 0, 0), accents=(('A', 734, 758, [1, .76, .10]),))

POSES = {
	# Initiation and priming: 1EYG is the deposited SSB tetramer, not a
	# calculated biological assembly.  The primase pose selects DnaG A from assembly 1.
	# These authored docking tilts preserve each reviewed bound camera at fraction one.
	'ssb': Pose('1EYG', ('A', 'B', 'C', 'D'), [[.35, .73, .30], [.47, .84, .34],
		[.29, .65, .26], [.56, .89, .40]], [21.79, 8.38, 17.52], [0, 0, 0],
		3.2, 3.4, None, motion=protein_motion.Pair('4MZ9', tuple(
			(chain, offset + first, offset + last)
			for chain, offset in zip('ABCD', (1000, 2000, 3000, 4000))
			for first, last in ((5, 20), (29, 37), (54, 80), (90, 106))))),
	'primase': Pose('3B39', ('A',), [[.78, .18, .57]], [-3.27, -23.04, 5.00],
		[36, 0, 0], 3.5, 3.7, '1', (-36, 0, 0)),

	# Pair arrival poses use their bound endpoint as the camera reference.
	'clamp_load': Pose('8VAQ', tuple('ABCDEFG'), LOADER_COLORS,
		[134.35, 139.81, 149.35], [-48.61, -19.5, 172.72], 2.7, 3.5, None,
		motion=protein_motion.Pair('8VAL', (('ABCDE', -2, 370),))),
	'helicase_load': Pose('6QEM', tuple('ABCDEFGHIJKL'), HELICASE_COLORS,
		[151.3, 149.48, 146.16], [19.76, .74, -52.48], 2.0, 3.35, None,
		# Illustrative DnaB linker groups do not measure hinge axes.
		motion=protein_motion.Pair('6QEL', (('ABCDE', 181, 468), ('GHIJK', 45, 220)),
			splits=(('ABCDEF', 170),))),
	'clamp': dataclasses.replace(POL3_POSE, chains=('B', 'C'),
		colors=[POL3_POSE.colors[1], POL3_POSE.colors[2]]),

	# Elongation and maturation: 5FKW chain P is the short primer (its 3-prime
	# terminus is the pivot) and points right.  8OOY chain P is the extending
	# primer and points left, placing Pol I in its replacement direction.
	'pol3': POL3_POSE,
	'pol3_cycle': Pose('5FKV', tuple('ABCDE'), POL3_POSE.colors + [[.06, .47, .59]],
		[120.665, 87.387, 145.969], [-117.678, -30.564, 30.646], 2.0, 3.7, None,
		# The illustrative Pol III alpha-tail groups do not measure hinge axes.
		motion=protein_motion.Pair('5FKU', (('BC', 1, 366),), splits=(('A', 929),))),
	'pol1': POL1_POSE,
	'pol1_cycle': dataclasses.replace(POL1_POSE, assembly=None, rotation=[-120, -30, 0],
		tilt_delta=(0, 0, 0),
		motion=protein_motion.Pair('8OO6', (('A', 325, 714), ('A', 776, 928)))),
	'ligase': Pose('2OWO', ('A',), [[.70, .08, .32]], [22.4, 10.4, 9.25],
		[-186, 60, 30], 4.0, 4.1, '1', (36, 0, 0)),

	# Human Top1 is a type IB single-strand swivel enzyme, not the bacterial
	# type IA or type II enzymes used elsewhere in this replication series.
	# The pivot is the PTR723 phosphorus covalently linked to author DNA C10.
	'top1': Pose('1A31', ('A',), [[.64, .23, .79]], [12.156, 5.486, 18.535],
		[86.4, 7.332, 9.344], 4.95, 3.7, None,
		motion=protein_motion.Hinge('A', (16.531, -14.394, 15.182),
			(.19690434, .55755123, -.80645230), 37, 0, (215, 433)),
		accents=(('A', 215, 433, [.8, .5, 1.0]),), viewport_size=640),

	# Signed angles use standard right-handed coordinates around chosen illustrative axes.
	'gyrase_gate': Pose('6RKS', ('A', 'B', 'C', 'D'), GYRASE_COLORS,
		[158.24, 158.39, 151.97], [-175.934, -88.135, -117.064], 2.6, 3.45, None,
		motion=protein_motion.Hinge('AB', (157.55182, 160.00406, 85.81782),
			(.47122817, -.88141063, -.03254704), -13.5, 13.5)),
	'topo4_gate': Pose('4I3H', ('A', 'B'), [[.34, .20, .75], [.60, .40, .92]],
		[42.14, -41.43, 29.47], [-80.497, 79.606, -25.843], 2.6, 3.35, None,
		motion=protein_motion.Hinge('B', (52.30366, -36.90476, 94.36845),
			(.3650664, -.93087373, .01416395), -19, 19)),

	'3R8F': Pose('3R8F', ('A', 'B', 'C', 'D'), [[.28, .74, .37], [.57, .84, .26],
		[.22, .67, .39], [.66, .86, .32]], [-8, -2, 50], [25, 0, 0], 1.85, 3.5),
	'loaded_motor': Pose('6QEM', tuple('ABCDEF'), GOLD,
		[150, 150, 165], [90, 0, 0], 1.8, 3.35),
	'bound_loader': Pose('6QEM', tuple('GHIJKL'), HELICASE_COLORS[6:],
		[150, 150, 165], [90, 0, 0], 1.8, 3.35),
	'4ESV': Pose('4ESV', tuple('ABCDEF'), GOLD, [101.41, 54.46, 90.75],
		[-44.86, 8.47, -82.53], 1.47, 3.7, '1', (-44, -8.5, -7.5)),
	'6RKS': Pose('6RKS', ('A', 'B', 'C', 'D'), GYRASE_COLORS, [158.24, 158.39, 151.97],
		[166, 60, -101.17], 1.95, 4.35, '1', (-9, 29.63, 0)),
}
