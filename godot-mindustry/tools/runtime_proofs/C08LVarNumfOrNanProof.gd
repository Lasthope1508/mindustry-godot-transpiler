# N3017: actual numfOrNan numeric receiver proof.
extends "res://tools/runtime_proofs/C08LVarNumericProofSupport.gd"

func _ready() -> void:
	_float_proof("java_method_numfOrNan_8", true, "C08LVarNumfOrNanProof")
