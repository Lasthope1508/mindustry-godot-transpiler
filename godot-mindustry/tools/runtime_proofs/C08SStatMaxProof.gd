extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ach: Array = [{"name": "kill1kEnemies", "completed": false, "service_achieved": false, "has_stat": true, "stat_name": "unitsDestroyed", "stat_value": 0, "stat_goal": 1000}]
	var r: Dictionary = state.source_sstat_max_state("unitsDestroyed", 1000, 999, ach, true, true, false, "bob")
	proof["max_greater_sets"] = r.get("did_set") == true
	var equal: Dictionary = state.source_sstat_max_state("unitsDestroyed", 999, 999, ach, true, true, false, "bob")
	proof["max_equal_no_set"] = equal.get("did_set") == false and equal.get("calls") == [] and equal.get("achievements") == []
	var less: Dictionary = state.source_sstat_max_state("unitsDestroyed", 5, 999, ach, true, true, false, "bob")
	proof["max_less_no_set"] = less.get("did_set") == false and less.get("calls") == []
	proof["max_set_calls_shape"] = r.get("calls").slice(0, 2) == [["set_stat", "unitsDestroyed", 1000], ["store_stats"]]
	proof["max_achievement_triggered"] = r.get("achievements").size() == 1 and r.get("achievements")[0].get("triggered") == true
	proof["max_name_amount_echoed"] = r.get("name") == "unitsDestroyed" and r.get("amount") == 1000 and r.get("current_value") == 999
	proof["max_did_set_is_bool"] = typeof(r.get("did_set")) == TYPE_BOOL
	proof["max_input_achievements_unmutated"] = ach[0].get("completed") == false and ach.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SStatMaxProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
