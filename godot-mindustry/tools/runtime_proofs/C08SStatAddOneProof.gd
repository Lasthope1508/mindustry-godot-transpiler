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
	var r: Dictionary = state.source_sstat_add_one_state("unitsDestroyed", 999, ach, true, true, false, "bob")
	proof["add_one_amount_is_one"] = r.get("amount") == 1 and r.get("new_value") == 1000 and r.get("current_value") == 999
	var direct: Dictionary = state.source_sstat_add_state("unitsDestroyed", 1, 999, ach, true, true, false, "bob")
	proof["add_one_matches_add"] = r.get("calls") == direct.get("calls") and r.get("new_value") == direct.get("new_value") and r.get("throws") == direct.get("throws")
	proof["add_one_calls_prefix_order"] = r.get("calls").slice(0, 2) == [["set_stat", "unitsDestroyed", 1000], ["store_stats"]]
	var zero: Dictionary = state.source_sstat_add_one_state("unitsDestroyed", 0, [], true, true, false, "bob")
	proof["add_one_from_zero"] = zero.get("new_value") == 1
	var wrap: Dictionary = state.source_sstat_add_one_state("unitsDestroyed", 2147483647, [], true, true, false, "bob")
	proof["add_one_int32_wrap"] = wrap.get("new_value") == -2147483648
	proof["add_one_own_stat_sees_new_value"] = r.get("achievements")[0].get("triggered") == true and r.get("achievements")[1].get("triggered") == false
	proof["add_one_no_achievements"] = zero.get("achievements") == [] and zero.get("throws") == false
	proof["add_one_input_unmutated"] = ach[0].get("completed") == false and ach.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SStatAddOneProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
