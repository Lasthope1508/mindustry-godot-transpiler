extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.getLandTimeIn() (N2700): core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_renderer_get_land_time_in_state(true, 30.0, 60.0, true)
	proof["null_animator_zero"] = state.source_renderer_get_land_time_in_state(false, 30.0, 60.0, true).get("land_time_in") == 0.0
	proof["launching_half"] = r.get("land_time_in") == 0.5
	proof["landing_half"] = state.source_renderer_get_land_time_in_state(true, 30.0, 60.0, false).get("land_time_in") == 0.5
	proof["launching_start_zero"] = state.source_renderer_get_land_time_in_state(true, 0.0, 60.0, true).get("land_time_in") == 0.0
	proof["landing_end_zero"] = state.source_renderer_get_land_time_in_state(true, 60.0, 60.0, false).get("land_time_in") == 0.0
	proof["unclamped_over_one"] = state.source_renderer_get_land_time_in_state(true, 90.0, 60.0, true).get("land_time_in") == 1.5
	proof["unclamped_negative"] = state.source_renderer_get_land_time_in_state(true, 90.0, 60.0, false).get("land_time_in") == -0.5
	proof["one_key"] = r.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererGetLandTimeInProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
