extends Node

const Proof=preload("res://tools/runtime_proofs/JavaEqualsAdmissionProof.gd")
var proof_state: Dictionary={}


func _ready() -> void:
	var matches:=Proof.evaluate()
	var v:=Engine.get_version_info()
	var build:="%s.%s.%s.%s.%s.%s" % [v.major,v.minor,v.patch,v.status,v.build,str(v.hash).left(9)]
	proof_state={"engine":build,"matches":matches,"passed":matches.values().all(func(value):return value==true),
		"scope":"closed base Object.equals admission and negative witnesses; no general reference domain or ConditionOp"}
	print("JAVA_EQUALS_ADMISSION_NATIVE "+JSON.stringify(proof_state))


func get_proof_state() -> Dictionary:
	return proof_state
