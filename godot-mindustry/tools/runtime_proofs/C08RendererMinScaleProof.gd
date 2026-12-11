extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.minScale() (N2671):
	# core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script).

	var cutscene: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 2.0, 1.0)
	var ingame: Dictionary = state.source_renderer_min_scale_state(false, 1.5, 0.5, 2.0, 1.0)
	var scaled: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 3.0, 1.0)
	var debug: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 2.0, 2.0)
	var again: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 2.0, 1.0)
	var _interleaved: Dictionary = state.source_renderer_get_scale_state(1.0)
	var third: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 2.0, 1.0)
	proof["cutscene_uses_min_zoom"] = cutscene.get("min_scale") == 3.0
	proof["ingame_uses_min_zoom_in_game"] = ingame.get("min_scale") == 1.0
	proof["scl_factor_scales"] = scaled.get("min_scale") == 4.5
	proof["debug_scale_applies"] = debug.get("min_scale") == 6.0
	proof["min_scale_one_key_envelope"] = cutscene.size() == 1 and cutscene.has("min_scale")
	proof["min_scale_deterministic"] = again == cutscene
	proof["min_scale_stateless_across_calls"] = third == cutscene
	proof["min_scale_is_float"] = typeof(cutscene.get("min_scale")) == TYPE_FLOAT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererMinScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
