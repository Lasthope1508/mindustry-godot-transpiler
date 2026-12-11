extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.isVisibleTile(Team, int, int) (N2692): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var fog: Dictionary = {1: {"static_data": [false, false, false, false, false, false], "read": [true, false, false, false, false, true]}}
	proof["is_visible_tile_fog_off_true"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, false, 3, 2, 1, 0).get("visible") == true
	proof["is_visible_tile_team_null_true"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, false, false, true, 3, 2, 1, 0).get("visible") == true
	proof["is_visible_tile_ai_true"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, true, true, 3, 2, 1, 0).get("visible") == true
	proof["is_visible_tile_data_null_false"] = state.source_fog_control_is_visible_tile_state(fog, true, 7, true, false, true, 3, 2, 0, 0).get("visible") == false and state.source_fog_control_is_visible_tile_state(fog, false, 1, true, false, true, 3, 2, 0, 0).get("visible") == false
	proof["is_visible_tile_inside_set"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, 0, 0).get("visible") == true and state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, 2, 1).get("visible") == true
	proof["is_visible_tile_inside_clear"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, 1, 0).get("visible") == false
	proof["is_visible_tile_clamp_high"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, 99, 99).get("visible") == true and state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, 99, 0).get("visible") == false
	proof["is_visible_tile_clamp_low"] = state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, -5, -5).get("visible") == true and state.source_fog_control_is_visible_tile_state(fog, true, 1, true, false, true, 3, 2, -5, 1).get("visible") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlIsVisibleTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
