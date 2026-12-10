extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.maxScale() (N2671):
	# core/src/mindustry/core/Renderer.java
	# Frame inputs are precomputed (see the register script).

	var cutscene: Dictionary = state.source_renderer_max_scale_state(true, 6.0, 4.0, 1.4, 1.0)
	var ingame: Dictionary = state.source_renderer_max_scale_state(false, 6.0, 4.0, 1.5, 1.0)
	var half: Dictionary = state.source_renderer_max_scale_state(true, 6.0, 4.0, 1.25, 1.0)
	var three_quarter: Dictionary = state.source_renderer_max_scale_state(true, 6.0, 4.0, 1.125, 1.0)
	var again: Dictionary = state.source_renderer_max_scale_state(true, 6.0, 4.0, 1.4, 1.0)
	var _interleaved: Dictionary = state.source_renderer_min_scale_state(true, 1.5, 0.5, 2.0, 1.0)
	var third: Dictionary = state.source_renderer_max_scale_state(true, 6.0, 4.0, 1.4, 1.0)
	proof["cutscene_rounds_down"] = cutscene.get("max_scale") == 8.0
	proof["ingame_uses_max_zoom_in_game"] = ingame.get("max_scale") == 6.0
	proof["half_rounds_up"] = half.get("max_scale") == 8.0
	proof["three_quarter_rounds_up"] = three_quarter.get("max_scale") == 7.0
	proof["max_scale_one_key_envelope"] = cutscene.size() == 1 and cutscene.has("max_scale")
	proof["max_scale_deterministic"] = again == cutscene
	proof["max_scale_stateless_across_calls"] = third == cutscene
	proof["max_scale_is_integral_float"] = typeof(cutscene.get("max_scale")) == TYPE_FLOAT and cutscene.get("max_scale") == floor(cutscene.get("max_scale"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererMaxScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
