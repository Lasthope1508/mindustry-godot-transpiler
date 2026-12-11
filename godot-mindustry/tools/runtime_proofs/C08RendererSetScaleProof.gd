extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.setScale(float) (N2700): core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var r: Dictionary = state.source_renderer_set_scale_state(3.0, false, 1.5, 0.5, 6.0, 6.0, 1.0, 1.0)
	proof["scale_set"] = r.get("target_scale") == 3.0
	proof["clamped_to_max"] = state.source_renderer_set_scale_state(99.0, false, 1.5, 0.5, 6.0, 6.0, 1.0, 1.0).get("target_scale") == 6.0
	proof["clamped_to_min"] = state.source_renderer_set_scale_state(0.1, false, 1.5, 0.5, 6.0, 6.0, 1.0, 1.0).get("target_scale") == 0.5
	proof["cutscene_min"] = state.source_renderer_set_scale_state(1.0, true, 1.5, 0.5, 6.0, 6.0, 1.0, 1.0).get("target_scale") == 1.5
	proof["scl_factor_applied"] = state.source_renderer_set_scale_state(1.0, false, 1.5, 0.5, 6.0, 6.0, 2.0, 1.0).get("target_scale") == 1.0
	proof["exact_bound_kept"] = state.source_renderer_set_scale_state(6.0, false, 1.5, 0.5, 6.0, 6.0, 1.0, 1.0).get("target_scale") == 6.0
	proof["one_key"] = r.size() == 1
	proof["target_is_float"] = typeof(r.get("target_scale")) == TYPE_FLOAT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererSetScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
