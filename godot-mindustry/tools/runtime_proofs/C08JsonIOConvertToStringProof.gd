extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_convert_to_string_state(true, "copper", {"name": "copper"}, "super")
	proof["mappable_name"] = r.get("result") == "copper"
	proof["mappable_no_super"] = r.get("ops").is_empty() and r.get("super_called") == false
	var s: Dictionary = state.source_json_io_convert_to_string_state(false, null, 42, "42")
	proof["super_result"] = s.get("result") == "42"
	proof["super_ops"] = s.get("ops") == [["super_convert_to_string", 42]]
	proof["null_object_super"] = state.source_json_io_convert_to_string_state(false, null, null, null).get("super_called") == true
	proof["empty_name_kept"] = state.source_json_io_convert_to_string_state(true, "", {}, "x").get("result") == ""
	proof["completed"] = r.get("completed") == true and s.get("completed") == true
	proof["super_called_flag"] = s.get("super_called") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOConvertToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
