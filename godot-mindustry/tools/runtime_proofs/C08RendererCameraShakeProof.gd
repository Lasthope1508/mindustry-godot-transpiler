extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.shake(float, float) (N2700): core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_renderer_camera_shake_state(1.0, 2.0, 4.0, 8.0)
	proof["intensity_raised"] = r.get("shake_intensity") == 4.0
	proof["time_raised"] = r.get("shake_time") == 8.0
	proof["reduction_recomputed"] = r.get("shake_reduction") == 0.5
	proof["intensity_clamped_100"] = state.source_renderer_camera_shake_state(0.0, 1.0, 250.0, 1.0).get("shake_intensity") == 100.0
	proof["negative_intensity_clamped_0"] = state.source_renderer_camera_shake_state(0.0, 1.0, -5.0, 1.0).get("shake_intensity") == 0.0
	var weak: Dictionary = state.source_renderer_camera_shake_state(10.0, 4.0, 2.0, 1.0)
	proof["weaker_shake_keeps_fields"] = weak.get("shake_intensity") == 10.0 and weak.get("shake_time") == 4.0 and weak.get("shake_reduction") == 2.5
	proof["zero_time_inf_reduction"] = is_inf(state.source_renderer_camera_shake_state(0.0, 0.0, 3.0, 0.0).get("shake_reduction"))
	proof["three_keys"] = r.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererCameraShakeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
