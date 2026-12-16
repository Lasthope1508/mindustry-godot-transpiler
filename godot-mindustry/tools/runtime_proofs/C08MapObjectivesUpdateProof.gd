extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var all0: Array = [{"qualified": false, "update_result": true}, {"qualified": true, "update_result": true}]
	var r0: Dictionary = state.source_map_objectives_update_state(all0, false)
	proof["upd_qualified_only"] = r0.get("ops") == [["update", 1], ["complete_objective", 1]]
	proof["upd_complete_when_true_host"] = r0.get("completed") == [1]
	var r2: Dictionary = state.source_map_objectives_update_state(all0, true)
	proof["upd_client_no_complete"] = r2.get("completed") == [] and r2.get("ops") == [["update", 1]]
	var r3: Dictionary = state.source_map_objectives_update_state([{"qualified": true, "update_result": false}], false)
	proof["upd_false_no_net_check"] = r3.get("net_client_checked") == 0 and r3.get("completed") == []
	var all4: Array = [{"qualified": true, "update_result": false}, {"qualified": true, "update_result": true}, {"qualified": false, "update_result": true}, {"qualified": true, "update_result": true}]
	var r4: Dictionary = state.source_map_objectives_update_state(all4, false)
	proof["upd_net_checked_only_on_true"] = r4.get("net_client_checked") == 2
	proof["upd_index_is_all_index"] = r4.get("completed") == [1, 3]
	var r6: Dictionary = state.source_map_objectives_update_state([], false)
	proof["upd_empty_all"] = r6.get("ops") == [] and r6.get("completed") == [] and r6.get("net_client_checked") == 0
	proof["upd_multiple_completed_order"] = r4.get("ops") == [["update", 0], ["update", 1], ["complete_objective", 1], ["update", 3], ["complete_objective", 3]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
