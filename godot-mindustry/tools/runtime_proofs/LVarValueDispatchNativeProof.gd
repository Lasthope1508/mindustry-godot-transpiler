# Visible MCP entry for the same native admission assertions as the isolated test.
extends Node

const Proof = preload("res://tools/runtime_proofs/LVarValueDispatchProof.gd")
const Inheritance = preload("res://tools/runtime_proofs/lvar_value_witnesses/InheritanceProof.gd")
var proof_state: Dictionary = {}


func _ready() -> void:
	var matches := {}
	var base_matches := Proof.evaluate()
	var inheritance_matches := Inheritance.evaluate()
	for key in base_matches:
		matches["base/" + key] = base_matches[key]
	for key in inheritance_matches:
		matches["inheritance/" + key] = inheritance_matches[key]
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	proof_state = {"engine": build, "matches": matches,
		"passed": matches.values().all(func(value): return value == true),
		"scope": "closed production base admission plus separate pinned virtual/super/refusal witnesses; no ConditionOp or arbitrary subclass acceptance"}
	print("LVAR_VALUE_DISPATCH_NATIVE " + JSON.stringify(proof_state))


func get_proof_state() -> Dictionary:
	return proof_state
