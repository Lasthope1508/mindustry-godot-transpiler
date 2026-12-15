extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cmap: Array = [
		[{"token": "a", "is_modded": true, "mod_is_dp_mod": true, "removed": false}, {"token": "b", "is_modded": true, "mod_is_dp_mod": false, "removed": false}],
		[{"token": "c", "is_modded": false, "mod_is_dp_mod": true, "removed": false}, {"token": "d", "is_modded": true, "mod_is_dp_mod": true, "removed": false}],
	]
	var r0: Dictionary = state.source_data_patcher_call_content_remove_state(cmap)
	proof["remove_only_modded_dp"] = r0.get("ops") == [["remove_content", "a"], ["remove_content", "d"]]
	proof["remove_sets_removed_flag"] = r0.get("content_map")[0][0].get("removed") == true and r0.get("content_map")[1][1].get("removed") == true
	proof["remove_ops_order"] = r0.get("ops")[0][1] == "a" and r0.get("ops")[1][1] == "d"
	proof["remove_visited_order"] = r0.get("visited") == ["a", "b", "c", "d"]
	proof["remove_input_not_mutated"] = cmap[0][0].get("removed") == false and cmap[1][1].get("removed") == false
	proof["remove_non_dp_kept"] = r0.get("content_map")[0][1].get("removed") == false
	proof["remove_vanilla_kept"] = r0.get("content_map")[1][0].get("removed") == false
	var r1: Dictionary = state.source_data_patcher_call_content_remove_state([])
	proof["remove_empty_map"] = r1.get("ops").is_empty() and r1.get("visited").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherCallContentRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
