extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var names: Array = ["copper", "lead", "coal", "sand"]
	var r: Dictionary = state.source_item_seq_write_state([3, 0, -2, 5], names)
	var zero: Dictionary = state.source_item_seq_write_state([0, 0, 0, 0], names)
	var empty: Dictionary = state.source_item_seq_write_state([], [])
	proof["isw_nonzero_ops_in_order"] = r.get("ops") == [["write_value", "copper", 3], ["write_value", "coal", -2], ["write_value", "sand", 5]]
	proof["isw_zero_skipped"] = r.get("ops").size() == 3
	proof["isw_negative_kept"] = r.get("ops")[1] == ["write_value", "coal", -2]
	proof["isw_all_zero_no_ops"] = zero.get("ops") == []
	proof["isw_empty_no_ops"] = empty.get("ops") == []
	proof["isw_op_shape"] = r.get("ops")[0][0] == "write_value" and r.get("ops")[0].size() == 3
	proof["isw_no_error_key"] = not r.has("error")
	proof["isw_result_is_dictionary"] = r is Dictionary
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
