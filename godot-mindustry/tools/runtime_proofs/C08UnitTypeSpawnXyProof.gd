extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"name": "crux"}
	var r: Dictionary = state.source_unit_type_spawn_xy_state(team, 3.0, 4.0)
	proof["unit_type_spawn_xy_rotation_zero"] = r.get("rotation") == 0.0
	proof["unit_type_spawn_xy_team"] = is_same(r.get("team"), team)
	proof["unit_type_spawn_xy_xy"] = r.get("x") == 3.0 and r.get("y") == 4.0
	proof["unit_type_spawn_xy_cons_null"] = r.get("cons") == null
	proof["unit_type_spawn_xy_chain_order"] = r.get("chain") == ["spawn_xy", "spawn_rotation"]
	proof["unit_type_spawn_xy_delegate_op"] = r.get("delegate_op") == {"op": "spawn_cons", "team": team, "x": 3.0, "y": 4.0, "rotation": 0.0, "cons": null}
	var r2: Dictionary = state.source_unit_type_spawn_xy_state(team, -1.5, -2.5)
	proof["unit_type_spawn_xy_negative_coords"] = r2.get("x") == -1.5 and r2.get("y") == -2.5 and r2.get("rotation") == 0.0
	proof["unit_type_spawn_xy_chain_length"] = r.get("chain").size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnXyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
