extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var result: Dictionary = state.source_data_patcher_unapply_state()
	proof["data_patcher_unapply_delegate_op"] = result.get("ops")[0][0] == "unapply"
	proof["data_patcher_unapply_reload_true"] = result.get("ops")[0][1] == true
	proof["data_patcher_unapply_single_op"] = result.get("ops").size() == 1
	var again: Dictionary = state.source_data_patcher_unapply_state()
	proof["data_patcher_unapply_fresh_ops"] = not is_same(result.get("ops"), again.get("ops"))
	proof["data_patcher_unapply_repeat_same"] = result.get("ops") == again.get("ops")
	proof["data_patcher_unapply_no_extra_ops"] = result.size() == 1
	proof["data_patcher_unapply_op_is_array"] = typeof(result.get("ops")[0]) == TYPE_ARRAY
	proof["data_patcher_unapply_op_size_two"] = result.get("ops")[0].size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherUnapplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
