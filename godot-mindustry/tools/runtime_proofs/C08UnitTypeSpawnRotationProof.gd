extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"name": "sharded"}
	var r: Dictionary = state.source_unit_type_spawn_rotation_state(team, 10.0, 20.0, 90.0)
	proof["unit_type_spawn_rotation_cons_null"] = r.get("cons") == null
	proof["unit_type_spawn_rotation_team"] = is_same(r.get("team"), team)
	proof["unit_type_spawn_rotation_xy"] = r.get("x") == 10.0 and r.get("y") == 20.0
	proof["unit_type_spawn_rotation_rotation"] = r.get("rotation") == 90.0
	proof["unit_type_spawn_rotation_chain"] = r.get("chain") == ["spawn_rotation"]
	proof["unit_type_spawn_rotation_delegate_op"] = r.get("delegate_op") == {"op": "spawn_cons", "team": team, "x": 10.0, "y": 20.0, "rotation": 90.0, "cons": null}
	var r2: Dictionary = state.source_unit_type_spawn_rotation_state(team, -5.5, -7.25, -45.0)
	proof["unit_type_spawn_rotation_negative_coords"] = r2.get("x") == -5.5 and r2.get("y") == -7.25 and r2.get("rotation") == -45.0
	var r3: Dictionary = state.source_unit_type_spawn_rotation_state(team, 0.0, 0.0, 0.0)
	proof["unit_type_spawn_rotation_zero"] = r3.get("rotation") == 0.0 and r3.get("x") == 0.0 and r3.get("y") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnRotationProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
