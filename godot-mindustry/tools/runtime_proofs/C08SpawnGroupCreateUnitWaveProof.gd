extends Node

const state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var group := {"type": "dagger"}
	var unit := {"name": "unit"}
	var r: Dictionary = state.source_spawn_group_create_unit_wave_state(group, "crux", 12, unit)
	var ops: Array = r.get("ops", [])
	proof["spawn_group_create_unit_wave_delegate_zeros"] = ops[0][2] == 0.0 and ops[0][3] == 0.0 and ops[0][4] == 0.0
	proof["spawn_group_create_unit_wave_empty_cons"] = ops[0][6] == "empty_cons"
	proof["spawn_group_create_unit_wave_identity"] = is_same(r.get("unit"), unit)
	proof["spawn_group_create_unit_wave_team_wave"] = ops[0][1] == "crux" and ops[0][5] == 12
	proof["spawn_group_create_unit_wave_single_op"] = ops.size() == 1 and ops[0][0] == "create_unit"
	proof["spawn_group_create_unit_wave_group_identity"] = is_same(ops[0][7], group)
	var r2: Dictionary = state.source_spawn_group_create_unit_wave_state(group, "sharded", 0, null)
	proof["spawn_group_create_unit_wave_null_result"] = r2.get("unit") == null and r2.get("ops", []).size() == 1
	proof["spawn_group_create_unit_wave_keys"] = r.keys() == ["unit", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SpawnGroupCreateUnitWaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
