extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.isDiscovered(Team, int, int) (N2692): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var fog: Dictionary = {1: {"static_data": [true, false, false, false, false, true], "read": [false, false, false, false, false, false]}}
	proof["is_discovered_static_off_true"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, false, 3, 2, 1, 0).get("discovered") == true
	proof["is_discovered_fog_off_true"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, false, false, true, 3, 2, 1, 0).get("discovered") == true
	proof["is_discovered_team_null_true"] = state.source_fog_control_is_discovered_state(fog, true, 1, false, false, true, true, 3, 2, 1, 0).get("discovered") == true
	proof["is_discovered_ai_true"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, true, true, true, 3, 2, 1, 0).get("discovered") == true
	proof["is_discovered_data_null_false"] = state.source_fog_control_is_discovered_state(fog, true, 7, true, false, true, true, 3, 2, 0, 0).get("discovered") == false and state.source_fog_control_is_discovered_state(fog, false, 1, true, false, true, true, 3, 2, 0, 0).get("discovered") == false
	proof["is_discovered_oob_false"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, 3, 0).get("discovered") == false and state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, -1, 0).get("discovered") == false and state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, 0, 2).get("discovered") == false
	proof["is_discovered_bit_set_true"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, 0, 0).get("discovered") == true and state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, 2, 1).get("discovered") == true
	proof["is_discovered_bit_clear_false"] = state.source_fog_control_is_discovered_state(fog, true, 1, true, false, true, true, 3, 2, 1, 0).get("discovered") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlIsDiscoveredProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
