extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var team: Dictionary = {"name": "sharded"}
	var cmd: Dictionary = {"name": "move"}
	var ab1: Dictionary = {"name": "shield"}
	var ab2: Dictionary = {"name": "regen"}
	var type_desc: Dictionary = {"flying": true, "lifetime": 600.0, "default_command": cmd}
	var unit: Dictionary = {"abilities": [ab1, ab2], "controller_is_command_ai": true, "is_timed_kill": true}
	var r: Dictionary = state.source_unit_type_create_state(type_desc, team, unit)
	proof["unit_type_create_team_and_type"] = is_same(unit.get("team"), team) and r.get("ops")[0] == {"op": "set_team", "team": team} and r.get("ops")[1] == {"op": "set_type", "type": type_desc}
	proof["unit_type_create_command_assigned"] = r.get("command_assigned") == true and is_same(unit.get("command"), cmd) and r.get("ops")[2] == {"op": "set_command", "command": cmd}
	var type_no_cmd: Dictionary = {"flying": false, "lifetime": 0.0, "default_command": null}
	var unit2: Dictionary = {"abilities": [], "controller_is_command_ai": true, "is_timed_kill": false}
	var r2: Dictionary = state.source_unit_type_create_state(type_no_cmd, team, unit2)
	var unit3: Dictionary = {"abilities": [], "controller_is_command_ai": false, "is_timed_kill": false}
	var r3: Dictionary = state.source_unit_type_create_state(type_desc, team, unit3)
	proof["unit_type_create_command_skipped"] = r2.get("command_assigned") == false and not unit2.has("command") and r3.get("command_assigned") == false and not unit3.has("command")
	proof["unit_type_create_abilities_order"] = r.get("ops")[3] == {"op": "ability_created", "ability": ab1} and r.get("ops")[4] == {"op": "ability_created", "ability": ab2}
	proof["unit_type_create_elevation_flying"] = unit.get("elevation") == 1.0 and r.get("elevation") == 1.0
	proof["unit_type_create_elevation_ground_heal"] = unit2.get("elevation") == 0.0 and r2.get("elevation") == 0.0 and r2.get("ops").has({"op": "heal"}) and r.get("ops").has({"op": "heal"})
	proof["unit_type_create_timed_kill_lifetime"] = r.get("ops").has({"op": "set_lifetime", "lifetime": 600.0}) and not r2.get("ops").has({"op": "set_lifetime", "lifetime": 0.0})
	proof["unit_type_create_unit_identity"] = is_same(r.get("unit"), unit)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeCreateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
