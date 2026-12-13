extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ach: Array = [
		{"name": "kill1kEnemies", "completed": false, "service_achieved": false, "has_stat": true, "stat_name": "unitsDestroyed", "stat_value": 0, "stat_goal": 1000},
		{"name": "launch30Times", "completed": false, "service_achieved": false, "has_stat": true, "stat_name": "timesLaunched", "stat_value": 29, "stat_goal": 30},
	]
	var r: Dictionary = state.source_sstat_add_state("unitsDestroyed", 250, 750, ach, true, true, false, "bob")
	proof["add_delegates_set_with_sum"] = r.get("new_value") == 1000 and r.get("amount") == 250 and r.get("current_value") == 750
	proof["add_calls_prefix_order"] = r.get("calls").slice(0, 2) == [["set_stat", "unitsDestroyed", 1000], ["store_stats"]]
	var neg: Dictionary = state.source_sstat_add_state("unitsDestroyed", -300, 750, [], true, true, false, "bob")
	proof["add_negative_amount"] = neg.get("new_value") == 450 and neg.get("calls") == [["set_stat", "unitsDestroyed", 450], ["store_stats"]]
	var wrap: Dictionary = state.source_sstat_add_state("unitsDestroyed", 10, 2147483640, [], true, true, false, "bob")
	proof["add_int32_wrap"] = wrap.get("new_value") == -2147483646
	proof["add_own_stat_sees_new_value"] = r.get("achievements")[0].get("triggered") == true and r.get("achievements")[1].get("triggered") == false
	var empty: Dictionary = state.source_sstat_add_state("unitsDestroyed", 7, 3, [], true, true, false, "bob")
	proof["add_no_achievements"] = empty.get("achievements") == [] and empty.get("throws") == false and empty.get("new_value") == 10
	var boom: Dictionary = state.source_sstat_add_state("unitsDestroyed", 250, 750, ach, true, true, true, null)
	proof["add_throws_stops_loop"] = boom.get("throws") == true and boom.get("achievements").size() == 1
	proof["add_input_unmutated"] = ach[0].get("completed") == false and ach.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SStatAddProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
