extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"id": "team"}
	var pos: Dictionary = {"x": 24.0, "y": 40.0}
	var r: Dictionary = state.source_unit_type_spawn_position_team_state(pos, team)
	proof["unit_type_spawn_position_team_delegate"] = r.get("x") == 24.0 and r.get("y") == 40.0
	proof["unit_type_spawn_position_team_chain"] = r.get("chain") == ["spawn_position_team", "spawn_team_position", "spawn_xy", "spawn_rotation"]
	proof["unit_type_spawn_position_team_rotation_zero"] = r.get("rotation") == 0.0
	proof["unit_type_spawn_position_team_cons_null"] = r.get("cons") == null and r.get("delegate_op").get("cons") == null
	proof["unit_type_spawn_position_team_pos_identity"] = is_same(r.get("pos"), pos)
	proof["unit_type_spawn_position_team_team_identity"] = is_same(r.get("team"), team)
	var rn: Dictionary = state.source_unit_type_spawn_position_team_state({"x": -8.0, "y": -16.0}, team)
	proof["unit_type_spawn_position_team_negative"] = rn.get("x") == -8.0 and rn.get("y") == -16.0
	var rz: Dictionary = state.source_unit_type_spawn_position_team_state({"x": 0.0, "y": 0.0}, team)
	proof["unit_type_spawn_position_team_zero"] = rz.get("x") == 0.0 and rz.get("y") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnPositionTeamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
