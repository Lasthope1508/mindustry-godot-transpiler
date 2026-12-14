extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sharded: Dictionary = {"team_id": 1, "plans": []}
	var active: Array = [{"team_id": 2, "plans": [{"x": 3, "y": 4, "rotation": 1, "block_id": 50, "config": "cfg"}]}, {"team_id": 3, "plans": []}]
	var r: Dictionary = state.source_save_version_write_team_blocks_state(active, sharded)
	var r2: Dictionary = state.source_save_version_write_team_blocks_state([sharded], sharded)
	proof["sharded_appended"] = r.get("team_ids") == [2, 3, 1]
	proof["sharded_not_duplicated"] = r2.get("team_ids") == [1] and r2.get("count") == 1
	proof["count_first"] = r.get("ops")[0] == ["write_int", 3]
	proof["team_order"] = r.get("ops")[1] == ["write_int", 2] and r.get("ops")[2] == ["write_int", 1]
	proof["plan_shorts"] = r.get("ops").slice(3, 7) == [["write_short", 3], ["write_short", 4], ["write_short", 1], ["write_short", 50]]
	proof["config_write_object"] = r.get("ops")[7] == ["write_object", "cfg"]
	proof["empty_plans"] = r.get("ops")[8] == ["write_int", 3] and r.get("ops")[9] == ["write_int", 0] and r.get("ops").size() == 12
	proof["input_not_mutated"] = active.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionWriteTeamBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
