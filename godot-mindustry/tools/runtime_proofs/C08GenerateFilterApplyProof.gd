extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var input: Dictionary = {"x": 3, "y": 4, "block": "stone", "floor": "sand", "overlay": "air"}
	var r: Dictionary = state.source_generate_filter_apply_state(input)
	proof["ga_ops_empty"] = r.get("ops") == []
	proof["ga_input_identity"] = is_same(r.get("input"), input)
	proof["ga_input_untouched"] = input.size() == 5 and input.get("block") == "stone" and input.get("x") == 3
	proof["ga_null_input_ok"] = state.source_generate_filter_apply_state(null).get("input") == null
	proof["ga_repeat_empty"] = state.source_generate_filter_apply_state(input).get("ops") == []
	proof["ga_no_error_key"] = not r.has("error")
	proof["ga_result_two_keys"] = r.size() == 2
	proof["ga_ops_is_array"] = r.get("ops") is Array
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
