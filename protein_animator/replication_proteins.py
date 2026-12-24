"""Reviewed native protein poses used by the bacterial replication clips."""

import dataclasses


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


GOLD = [[1, .59, .10], [1, .79, .22], [.96, .49, .07],
	[1, .71, .12], [1, .56, .05], [1, .85, .29]]

# The beta clamp used for the Pol III handoff is a subset of the same deposited
# complex. Sharing its camera and primer-end pivot keeps the handoff registered.
POL3_POSE = Pose('5FKW', tuple('ABCD'), [[.10, .63, .42], [.96, .42, .09],
	[1, .60, .15], [.20, .50, .32]], [121.1, 87.8, 145.5], [-120, -30, 30],
	2.0, 3.7)

POSES = {
	# Initiation and priming: 1EYG is the deposited SSB tetramer, not a
	# calculated biological assembly.  The primase pose selects DnaG A from assembly 1.
	'ssb': Pose('1EYG', ('A', 'B', 'C', 'D'), [[.35, .73, .30], [.47, .84, .34],
		[.29, .65, .26], [.56, .89, .40]], [21.79, 8.38, 17.52], [0, 0, 0],
		3.2, 3.4, None),
	'primase': Pose('3B39', ('A',), [[.78, .18, .57]], [-3.27, -23.04, 5.00],
		[0, 0, 0], 3.5, 3.7),

	# Clamp loading: both deposited conformers present the beta clamp on the
	# left of the loader. A--E are loader; F--G are beta clamp.
	'loader_open': Pose('8VAM', tuple('ABCDEFG'), [[.10, .22, .43], [.16, .31, .56],
		[.11, .26, .49], [.20, .36, .62], [.14, .29, .52], [.96, .42, .09],
		[1, .60, .15]], [147.26, 145.23, 143.09], [-120, 30, 120], 2.0, 3.8),
	'loader_closed': Pose('8VAR', tuple('ABCDEFG'), [[.10, .22, .43], [.16, .31, .56],
		[.11, .26, .49], [.20, .36, .62], [.14, .29, .52], [.96, .42, .09],
		[1, .60, .15]], [127.0, 123.4, 119.8], [60, -30, -120], 2.0, 3.8),
	'clamp': dataclasses.replace(POL3_POSE, chains=('B', 'C'),
		colors=[POL3_POSE.colors[1], POL3_POSE.colors[2]]),

	# Elongation and maturation: 5FKW chain P is the short primer (its 3-prime
	# terminus is the pivot) and points right.  8OOY chain P is the extending
	# primer and points left, placing Pol I in its replacement direction.
	'pol3': POL3_POSE,
	'pol1': Pose('8OOY', ('A',), [[.78, .42, .10]], [108.3, 112.6, 93.7],
		[-120, -30, 0], 3.2, 4.1),
	'ligase': Pose('2OWO', ('A',), [[.70, .08, .32]], [22.4, 10.4, 9.25],
		[-150, 60, 30], 4.0, 4.1),

	# Topoisomerase IV is represented by two deposited ParC--ParE fusion chains.
	# The G-DNA mean is its visual gate pivot; this rotation makes G level.
	'topo4': Pose('4I3H', ('A', 'B'), [[.34, .20, .75], [.50, .30, .88]],
		[42.14, -41.43, 29.47], [15, 75, 150], 1.8, 4.0),

	'3R8F': Pose('3R8F', ('A', 'B', 'C', 'D'), [[.28, .74, .37], [.57, .84, .26],
		[.22, .67, .39], [.66, .86, .32]], [-8, -2, 50], [25, 0, 0], 1.85, 3.5),
	'6QEL': Pose('6QEL', tuple('ABCDEFGHIJKL'), GOLD + [[.94, .29, .24], [1, .49, .38],
		[.82, .18, .22]] * 2, [154, 150, 165], [90, 0, 0], 1.8, 3.35),
	'6QEM': Pose('6QEM', tuple('ABCDEFGHIJKL'), GOLD + [[.94, .29, .24], [1, .49, .38],
		[.82, .18, .22]] * 2, [150, 150, 165], [90, 0, 0], 1.8, 3.35),
	'4ESV': Pose('4ESV', tuple('ABCDEF'), GOLD, [101.41, 54.46, 90.75],
		[-44.86, 8.47, -82.53], 1.47, 3.7, '1', (-44, -8.5, -7.5)),
	'6RKS': Pose('6RKS', ('A', 'B', 'C', 'D'), [[.61, .40, .87], [.82, .65, 1],
		[.69, .50, .98], [.48, .31, .85]], [158.24, 158.39, 151.97],
		[166, 60, -101.17], 1.95, 4.35, '1', (-9, 29.63, 0)),
}
