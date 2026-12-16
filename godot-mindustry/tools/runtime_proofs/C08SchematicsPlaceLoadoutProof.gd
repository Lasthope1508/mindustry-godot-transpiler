extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schem := {"name": "loadout"}
	var team := {"name": "sharded"}
	var r: Dictionary = state.source_schematics_place_loadout_state(schem, 3, 4, team, false, "")
	proof["schematics_place_loadout_ops"] = r.get("ops") == [["place_loadout", schem, 3, 4, team]]
	proof["schematics_place_loadout_identity"] = is_same(r.get("ops", [[null, null]])[0][1], schem) and is_same(r.get("ops", [[null, null, null, null, null]])[0][4], team)
	proof["schematics_place_loadout_default_team"] = r.get("ops", [[null, null, null, null, null]])[0][4] == team
	proof["schematics_place_loadout_coords"] = r.get("ops", [[null, null, 0, 0]])[0][2] == 3 and r.get("ops", [[null, null, 0, 0]])[0][3] == 4
	proof["schematics_place_loadout_no_throw"] = r.get("throws") == false and r.get("error") == null
	var r2: Dictionary = state.source_schematics_place_loadout_state(schem, 3, 4, team, true, "Loadout schematic has no core tile!")
	proof["schematics_place_loadout_throw_propagates"] = r2.get("throws") == true and r2.get("error") == "Loadout schematic has no core tile!" and r2.get("ops", []).size() == 1
	proof["schematics_place_loadout_keys"] = r.keys() == ["ops", "throws", "error"]
	proof["schematics_place_loadout_repeatable"] = state.source_schematics_place_loadout_state(schem, 3, 4, team, false, "").get("ops") == r.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsPlaceLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
