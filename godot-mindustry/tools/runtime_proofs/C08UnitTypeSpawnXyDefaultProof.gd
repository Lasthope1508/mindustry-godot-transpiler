extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var def_team: Dictionary = {"name": "sharded"}
	var r: Dictionary = state.source_unit_type_spawn_xy_default_state(def_team, 8.0, 9.0)
	proof["unit_type_spawn_xy_default_team"] = is_same(r.get("team"), def_team)
	proof["unit_type_spawn_xy_default_rotation_zero"] = r.get("rotation") == 0.0
	proof["unit_type_spawn_xy_default_xy"] = r.get("x") == 8.0 and r.get("y") == 9.0
	proof["unit_type_spawn_xy_default_cons_null"] = r.get("cons") == null
	proof["unit_type_spawn_xy_default_chain_order"] = r.get("chain") == ["spawn_xy_default", "spawn_xy", "spawn_rotation"]
	proof["unit_type_spawn_xy_default_chain_length"] = r.get("chain").size() == 3
	proof["unit_type_spawn_xy_default_delegate_team"] = is_same(r.get("delegate_op").get("team"), def_team)
	var r2: Dictionary = state.source_unit_type_spawn_xy_default_state(def_team, -8.0, -9.0)
	proof["unit_type_spawn_xy_default_negative_coords"] = r2.get("x") == -8.0 and r2.get("y") == -9.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeSpawnXyDefaultProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
