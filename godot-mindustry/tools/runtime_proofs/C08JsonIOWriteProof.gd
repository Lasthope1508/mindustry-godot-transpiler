extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_write_state({"a": 1}, "Rules", "{a:1}")
	proof["to_json_op"] = r.get("ops") == [["to_json", {"a": 1}, "Rules"]]
	proof["result_text"] = r.get("result") == "{a:1}" and r.get("error") == "" and r.get("completed") == true
	var n: Dictionary = state.source_json_io_write_state(null, "Rules", "{a:1}")
	proof["null_object_throws"] = n.get("completed") == false and n.get("error") == "NullPointerException"
	proof["null_no_to_json"] = n.get("ops") == [] and n.get("result") == null
	var s: Dictionary = state.source_json_io_write_state("x", "String", "x")
	proof["string_object"] = s.get("result") == "x" and s.get("ops")[0][2] == "String"
	var a: Dictionary = state.source_json_io_write_state([1], "Seq", "[1]")
	proof["seq_object"] = a.get("result") == "[1]"
	proof["known_type_is_runtime_class"] = r.get("ops")[0][2] == "Rules"
	proof["empty_text_kept"] = state.source_json_io_write_state({}, "Rules", "{}").get("result") == "{}"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
