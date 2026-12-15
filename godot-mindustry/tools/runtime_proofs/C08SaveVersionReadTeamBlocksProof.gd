extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var teams: Array = [
		{"team_id": 258, "blocks": [
			{"x": 1, "y": 2, "rotation": 3, "block_id": 4, "config": "a"},
			{"x": 1, "y": 2, "rotation": 0, "block_id": 9, "config": "dup"},
			{"x": -1, "y": 5, "rotation": 1, "block_id": 6, "config": null}]},
		{"team_id": 7, "blocks_count": 5000, "blocks": []},
		{"team_id": 8, "blocks_count": -3, "blocks": [{"x": 0, "y": 0, "rotation": 0, "block_id": 1, "config": "x"}]}]
	var r: Dictionary = state.source_save_version_read_team_blocks_state(teams)
	var ops: Array = r.get("ops")
	var out_teams: Array = r.get("teams")
	proof["team_count_first"] = ops[0] == ["read_int", 3] and r.get("count") == 3
	proof["team_id_wrapped"] = out_teams[0].get("team_id") == 2
	proof["capacity_capped"] = out_teams[1].get("capacity") == 1000 and out_teams[0].get("capacity") == 3
	proof["shorts_and_object_ops"] = ops.has(["read_short", 1]) and ops.has(["read_object", "dup"])
	proof["duplicate_position_skipped"] = out_teams[0].get("plans").size() == 2
	proof["first_plan_wins"] = out_teams[0].get("plans")[0].get("config") == "a" and out_teams[0].get("plans")[0].get("block_id") == 4
	proof["negative_blocks_noop"] = out_teams[2].get("plans").is_empty() and out_teams[2].get("capacity") == -3
	proof["order_preserved"] = out_teams[0].get("plans")[1].get("x") == -1 and out_teams[2].get("team_id") == 8

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadTeamBlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
