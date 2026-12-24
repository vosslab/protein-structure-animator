"""Draw the type IIA gyrase DNA-gate closeup in the replication lesson.

The 6RKS projection is deposited structural material. The staggered breaks,
gate motion, and transported duplex are explanatory classroom geometry.
"""

import protein_animator.replication as rep
import protein_animator.type_ii_gate as type_ii_gate


PURPLE = '#6d3fa0'


#============================================
def closeup(elapsed: float, protein: rep.Protein) -> str:
	"""Return the full-screen local 0--8 second type IIA gyrase closeup body.

	Args:
		elapsed: Local closeup time in seconds.
		protein: Resolver for deposited protein SVG poses.

	Returns:
		The classroom SVG body for the gyrase mechanism.
	"""
	values = type_ii_gate.state(elapsed)
	# The native C-alpha gate pose uses an illustrative opposing rigid hinge motion.
	# Its opening comes from the same state that separates the drawn DNA gate.
	art = rep.place(protein('gyrase_gate', progress=values.gate_open), 640, 269, 1.22)
	art += type_ii_gate.drawing(values, rep.BLUE, rep.TEAL, rep.BLUE, rep.TEAL)
	art += rep.label('DNA gyrase (type IIA topoisomerase)', 640, 58, 40, PURPLE)
	captions = {
		'sites_lit': 'Gyrase selects two staggered backbone bonds.',
		'backbones_cut': 'Gyrase cuts both backbones and grips the two 5&#8242; ends.',
		'gate_opening': 'The DNA gate opens between the staggered cuts.',
		'duplex_passage': 'An intact duplex passes through the gate (end view).',
		'gate_closing': 'The gate closes as gyrase reseals both backbones.',
		'backbones_resealed': 'Both backbones reseal. The DNA is continuous again.'}
	art += rep.caption(elapsed, [(0, captions[values.phase])])
	return art
