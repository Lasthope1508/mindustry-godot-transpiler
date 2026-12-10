# Visible MCP entry; same assertions as the isolated headless fixture.
extends Node

const Proof = preload("res://tools/runtime_proofs/JavaObjectReferenceProof.gd")
var proof_state: Dictionary = {}


func _ready() -> void:
	var matches := Proof.evaluate()
	var v := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [v.major, v.minor, v.patch, v.status, v.build, str(v.hash).left(9)]
	proof_state = {"engine": build, "matches": matches,
		"passed": matches.values().all(func(value): return value == true),
		"scope": "default Object identity prerequisite and direct synthetic witnesses; no production virtual equals cohort, Structs.eq or ConditionOp"}
	print("JAVA_OBJECT_REFERENCE_NATIVE " + JSON.stringify(proof_state))


func get_proof_state() -> Dictionary:
	return proof_state
