extends Node

const Proof = preload("res://tools/runtime_proofs/JavaBoxedFloatReferencesProof.gd")
var proof_state: Dictionary = {}


func _ready() -> void:
	proof_state = Proof.evaluate()
	var version := Engine.get_version_info()
	proof_state["engine"] = "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state["passed"] = proof_state.matches.values().all(func(value): return value == true)
	print("JAVA_BOXED_FLOAT_REFERENCES_NATIVE " + JSON.stringify(proof_state))


func get_proof_state() -> Dictionary:
	return proof_state
