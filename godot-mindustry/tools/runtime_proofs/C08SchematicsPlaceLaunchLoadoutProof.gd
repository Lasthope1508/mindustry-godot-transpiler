extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var loadout := {"name": "launch"}
	var team := {"name": "sharded"}
	var resources := {"copper": 100}
	var r: Dictionary = state.source_schematics_place_launch_loadout_state(3, 4, loadout, team, true, resources)
	proof["schematics_place_launch_loadout_ops"] = r.get("ops") == [["place_loadout", loadout, 3, 4, team], ["items_add", resources]]
	proof["schematics_place_launch_loadout_identity"] = is_same(r.get("ops", [[null, null]])[0][1], loadout) and is_same(r.get("ops", [[null], [null, null]])[1][1], resources)
	proof["schematics_place_launch_loadout_no_throw"] = r.get("throws") == false and r.get("error") == null
	var r2: Dictionary = state.source_schematics_place_launch_loadout_state(3, 4, loadout, team, false, resources)
	proof["schematics_place_launch_loadout_no_core_throws"] = r2.get("throws") == true and r2.get("error") == "No core at loadout coordinates!" and r2.get("ops", []).size() == 1
	proof["schematics_place_launch_loadout_place_first"] = r2.get("ops", [])[0][0] == "place_loadout"
	proof["schematics_place_launch_loadout_keys"] = r.keys() == ["ops", "throws", "error"]
	proof["schematics_place_launch_loadout_repeatable"] = state.source_schematics_place_launch_loadout_state(3, 4, loadout, team, true, resources).get("ops") == r.get("ops")
	proof["schematics_place_launch_loadout_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsPlaceLaunchLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
