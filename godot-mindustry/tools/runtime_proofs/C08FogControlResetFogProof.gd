extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FogControl.resetFog() (N2692): core/src/mindustry/game/FogControl.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var fog: Dictionary = {1: {"static_data": [true], "read": [true]}}
	var reset: Dictionary = state.source_fog_control_reset_fog_state(fog, true)
	proof["reset_fog_present_null"] = reset.get("fog") == null
	proof["reset_fog_present_flag"] = reset.get("fog_present") == false
	proof["reset_fog_absent_null"] = state.source_fog_control_reset_fog_state(fog, false).get("fog") == null
	proof["reset_fog_absent_flag"] = state.source_fog_control_reset_fog_state(fog, false).get("fog_present") == false
	proof["reset_fog_input_unmutated"] = fog.size() == 1 and fog[1].get("static_data") == [true]
	proof["reset_fog_two_keys"] = reset.size() == 2
	proof["reset_fog_idempotent"] = state.source_fog_control_reset_fog_state({}, reset.get("fog_present")).get("fog") == null
	proof["reset_fog_empty_dict"] = state.source_fog_control_reset_fog_state({}, true).get("fog_present") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlResetFogProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
