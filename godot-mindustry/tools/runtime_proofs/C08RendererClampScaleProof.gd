extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.clampScale() (N2679):
	# core/src/mindustry/core/Renderer.java:513-515
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_renderer_clamp_scale_state(0.1, false, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0)
	proof["clamp_below_min"] = result.get("target_scale") == 0.5
	proof["clamp_above_max"] = state.source_renderer_clamp_scale_state(10.0, false, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") == 4.0
	proof["clamp_inside_unchanged"] = state.source_renderer_clamp_scale_state(2.5, false, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") == 2.5
	proof["clamp_cutscene_min"] = absf(state.source_renderer_clamp_scale_state(0.05, true, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") - 0.1) < 0.000001
	proof["clamp_cutscene_max"] = state.source_renderer_clamp_scale_state(3.0, true, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") == 2.0
	proof["clamp_exact_bounds"] = state.source_renderer_clamp_scale_state(0.5, false, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") == 0.5 and state.source_renderer_clamp_scale_state(4.0, false, 0.1, 0.5, 2.0, 4.0, 1.0, 1.0).get("target_scale") == 4.0
	proof["clamp_scl_factor"] = state.source_renderer_clamp_scale_state(0.5, false, 0.1, 0.5, 2.0, 4.0, 2.0, 1.0).get("target_scale") == 1.0
	proof["clamp_one_key_envelope"] = result.size() == 1 and typeof(result.get("target_scale")) == TYPE_FLOAT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererClampScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
