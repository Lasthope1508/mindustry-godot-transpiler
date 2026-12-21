extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_copy_state({"a": 1}, "Rules", "{a:1}", {"a": 1})
	proof["write_then_read"] = r.get("ops") == [["write", {"a": 1}], ["read", "Rules", "{a:1}"]]
	proof["result_is_copy"] = r.get("result") == {"a": 1} and r.get("completed") == true
	var legacy: Dictionary = state.source_json_io_copy_state({"a": 1}, "Rules", "{class:io.anuke.Rules}", {"a": 1})
	proof["read_strips_io_anuke"] = legacy.get("ops")[1][2] == "{class:Rules}"
	var n: Dictionary = state.source_json_io_copy_state(null, "Rules", "{}", null)
	proof["null_object_throws_first"] = n.get("completed") == false and n.get("error") == "NullPointerException" and n.get("ops") == []
	proof["null_result"] = n.get("result") == null
	var s: Dictionary = state.source_json_io_copy_state("x", "String", "x", "x")
	proof["string_copy"] = s.get("result") == "x" and s.get("ops")[1][1] == "String"
	proof["error_empty_on_success"] = r.get("error") == ""
	proof["class_from_object"] = legacy.get("ops")[1][1] == "Rules"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
