extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"name": "malis"}
	var pos: Dictionary = {"x": 12.5, "y": 33.75}
	var r: Dictionary = state.source_unit_type_spawn_team_position_state(team, pos)
	proof["unit_type_spawn_team_position_xy"] = r.get("x") == 12.5 and r.get("y") == 33.75
	proof["unit_type_spawn_team_position_team"] = is_same(r.get("team"), team)
	proof["unit_type_spawn_team_position_rotation_zero"] = r.get("rotation") == 0.0
	proof["unit_type_spawn_team_position_cons_null"] = r.get("cons") == null
	proof["unit_type_spawn_team_position_chain_order"] = r.get("chain") == ["spawn_team_position", "spawn_xy", "spawn_rotation"]
	proof["unit_type_spawn_team_position_pos_identity"] = is_same(r.get("pos"), pos)
	proof["unit_type_spawn_team_position_delegate_xy"] = r.get("delegate_op").get("x") == 12.5 and r.get("delegate_op").get("y") == 33.75
	var pos2: Dictionary = {"x": 0.125, "y": -0.375}
	var r2: Dictionary = state.source_unit_type_spawn_team_position_state(team, pos2)
	proof["unit_type_spawn_team_position_fractional"] = r2.get("x") == 0.125 and r2.get("y") == -0.375

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnTeamPositionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
