extends Node

const state := preload("res://src/game/SourceWaveSpawnRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var group := {"type": "dagger", "effect": "overdrive", "items": {"item": "copper", "amount": 5}, "payloads": ["flare", null, "nova"], "shields": 10.0, "shield_scaling": 2.5, "begin": 4}
	var unit := {"team": "crux", "is_payloadc": true}
	var p1 := {"name": "p1"}
	var p2 := {"name": "p2"}
	var cons := {"name": "cons"}
	var r: Dictionary = state.source_spawn_group_create_unit_state(group, "crux", 8.0, 16.0, 90.0, 8, cons, unit, [p1, p2])
	var ops: Array = r.get("ops", [])
	proof["spawn_group_create_unit_spawn_op"] = ops[0] == ["spawn", "dagger", "crux", 8.0, 16.0, 90.0, cons]
	proof["spawn_group_create_unit_effect_duration"] = ops.has(["apply", "overdrive", 999999.0])
	proof["spawn_group_create_unit_items"] = ops.has(["add_item", "copper", 5])
	proof["spawn_group_create_unit_shield_formula"] = r.get("shield") == 20.0 and unit.get("shield") == 20.0
	var unit2 := {"team": "crux", "is_payloadc": false}
	var r2: Dictionary = state.source_spawn_group_create_unit_state(group, "crux", 0.0, 0.0, 0.0, 0, cons, unit2, [])
	proof["spawn_group_create_unit_shield_floor_zero"] = r2.get("shield") == 0.0
	proof["spawn_group_create_unit_payload_skip_null"] = ops.has(["create_payload", "flare", "crux"]) and ops.has(["pickup", p1]) and ops.has(["create_payload", "nova", "crux"]) and ops.has(["pickup", p2]) and ops.size() == 7
	proof["spawn_group_create_unit_non_payloadc_no_ops"] = r2.get("ops", []).size() == 3
	proof["spawn_group_create_unit_keys"] = r.keys() == ["unit", "ops", "shield"] and is_same(r.get("unit"), unit)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SpawnGroupCreateUnitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
