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
	var r: Dictionary = state.source_sstat_set_state("unitsDestroyed", 1000, ach, true, true, false, "bob")
	proof["set_calls_prefix_order"] = r.get("calls").slice(0, 2) == [["set_stat", "unitsDestroyed", 1000], ["store_stats"]] and r.get("calls").size() == 4
	proof["set_visited_order"] = r.get("achievements").size() == 2 and r.get("achievements")[0].get("name") == "kill1kEnemies" and r.get("achievements")[1].get("name") == "launch30Times"
	proof["set_own_stat_sees_new_amount"] = r.get("achievements")[0].get("triggered") == true
	proof["set_other_stat_uses_frame_value"] = r.get("achievements")[1].get("triggered") == false and r.get("achievements")[1].get("stat_evaluated") == true
	var empty: Dictionary = state.source_sstat_set_state("unitsDestroyed", 7, [], true, true, false, "bob")
	proof["set_no_achievements"] = empty.get("calls") == [["set_stat", "unitsDestroyed", 7], ["store_stats"]] and empty.get("achievements") == [] and empty.get("throws") == false
	var done: Dictionary = state.source_sstat_set_state("unitsDestroyed", 1000, [{"name": "kill1kEnemies", "completed": true, "service_achieved": false, "has_stat": true, "stat_name": "unitsDestroyed", "stat_value": 0, "stat_goal": 1000}], true, true, false, "bob")
	proof["set_already_achieved_skipped"] = done.get("achievements")[0].get("triggered") == false and done.get("calls").size() == 2
	var boom: Dictionary = state.source_sstat_set_state("unitsDestroyed", 1000, ach, true, true, true, null)
	proof["set_throws_stops_loop"] = boom.get("throws") == true and boom.get("achievements").size() == 1
	proof["set_input_unmutated"] = ach[0].get("completed") == false and ach.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SStatSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
