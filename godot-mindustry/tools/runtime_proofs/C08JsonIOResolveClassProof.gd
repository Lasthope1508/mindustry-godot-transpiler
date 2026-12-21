extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_resolve_class_state("mindustry.type.Item", "class Item", true, false)
	proof["serializable_returns"] = r.get("result") == "class Item" and r.get("completed") == true
	proof["serializable_short_circuit"] = r.get("json_serializable_evaluated") == false
	var j: Dictionary = state.source_json_io_resolve_class_state("x.Y", "class Y", false, true)
	proof["json_serializable_returns"] = j.get("result") == "class Y"
	proof["json_evaluated"] = j.get("json_serializable_evaluated") == true
	var e: Dictionary = state.source_json_io_resolve_class_state("java.lang.Runtime", "class Runtime", false, false)
	proof["disallowed_throws"] = e.get("error") == "SerializationException" and e.get("completed") == false and e.get("result") == null
	proof["disallowed_message"] = e.get("message") == "Class deserialization not allowed: class Runtime"
	var n: Dictionary = state.source_json_io_resolve_class_state("nope", null, false, false)
	proof["null_result_npe"] = n.get("error") == "NullPointerException" and n.get("json_serializable_evaluated") == false
	proof["ops_shape"] = r.get("ops") == [["super_resolve_class", "mindustry.type.Item"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOResolveClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
