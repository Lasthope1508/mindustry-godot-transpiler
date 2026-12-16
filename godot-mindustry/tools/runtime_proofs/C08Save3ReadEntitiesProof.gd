extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var entries: Array = [[1, [[10, 20, 2, 5, 77], [40000, -40000, 0, 3, -1]]], [2, []]]
	var r: Dictionary = state.source_save3_read_entities_state(2, entries, "", "")
	proof["team_loop_order"] = r.get("ops")[0] == ["read_int", "teamc", 2] and r.get("ops")[1] == ["team_get", 1] and r.get("ops")[2] == ["team_data", 1] and r.get("ops")[3] == ["read_int", "blocks", 2]
	proof["plans_collected"] = r.get("plans").size() == 2 and r.get("plans")[0] == [1, 10, 20, 2, 5, 77]
	proof["short_narrowing"] = r.get("plans")[1] == [1, -25536, 25536, 0, 3, -1]
	var neg: Dictionary = state.source_save3_read_entities_state(-3, entries, "", "")
	proof["negative_teamc_skips_teams"] = neg.get("plans").is_empty() and neg.get("ops").size() == 2 and neg.get("completed") == true
	proof["legacy_after_teams"] = r.get("ops")[-1] == ["read_legacy_entities"] and r.get("completed") == true
	var t: Dictionary = state.source_save3_read_entities_state(2, entries, "add_plan_0_1", "IOException")
	proof["throw_in_plan_stops"] = t.get("completed") == false and t.get("plans").size() == 1 and t.get("error") == "IOException"
	var lt: Dictionary = state.source_save3_read_entities_state(2, entries, "read_legacy_entities", "IOException")
	proof["legacy_throw_after_plans"] = lt.get("completed") == false and lt.get("plans").size() == 2
	var empty: Dictionary = state.source_save3_read_entities_state(0, [], "", "")
	proof["empty_teams_still_legacy"] = empty.get("ops") == [["read_int", "teamc", 0], ["read_legacy_entities"]] and empty.get("completed") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save3ReadEntitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
