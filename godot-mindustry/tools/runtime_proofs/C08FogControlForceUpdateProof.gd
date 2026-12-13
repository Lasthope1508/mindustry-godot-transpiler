extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var fog: Dictionary = {3: {"dynamic_updated": false}}
	var r: Dictionary = state.source_fog_control_force_update_state(3, 3, 10, 20, 5.4, true, true, false, 3, fog, true, [])
	proof["force_sets_dynamic_and_pushes"] = r.get("dynamic_updated") == true and r.get("pushed") == true and r.get("handled") == true and r.get("fog")[3].get("dynamic_updated") == true
	proof["force_packs_event_fields"] = r.get("event") == (10 | (20 << 16) | (5 << 32) | (3 << 48)) and r.get("static_events") == [r.get("event")]
	var half: Dictionary = state.source_fog_control_force_update_state(3, 3, 10, 20, 5.5, true, true, false, 3, {3: {"dynamic_updated": false}}, true, [])
	proof["force_rounds_radius_half_up"] = half.get("event") == (10 | (20 << 16) | (6 << 32) | (3 << 48))
	var nostatic: Dictionary = state.source_fog_control_force_update_state(3, 3, 10, 20, 5.4, true, false, false, 3, {3: {"dynamic_updated": false}}, true, [])
	proof["force_no_static_fog_no_push"] = nostatic.get("dynamic_updated") == true and nostatic.get("pushed") == false and nostatic.get("static_events") == []
	var off: Dictionary = state.source_fog_control_force_update_state(3, 3, 10, 20, 5.4, false, true, false, 3, {3: {"dynamic_updated": false}}, true, [])
	proof["force_rules_fog_off_noop"] = off.get("dynamic_updated") == false and off.get("pushed") == false and off.get("throws") == false
	var missing: Dictionary = state.source_fog_control_force_update_state(9, 9, 10, 20, 5.4, true, true, false, 9, {3: {"dynamic_updated": false}}, true, [])
	proof["force_missing_team_noop"] = missing.get("dynamic_updated") == false and missing.get("pushed") == false and missing.get("throws") == false
	var boom: Dictionary = state.source_fog_control_force_update_state(3, 3, 10, 20, 5.4, true, true, false, 3, {}, false, [])
	proof["force_null_fog_throws"] = boom.get("throws") == true and boom.get("pushed") == false
	proof["force_input_fog_not_mutated"] = fog[3].get("dynamic_updated") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlForceUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
