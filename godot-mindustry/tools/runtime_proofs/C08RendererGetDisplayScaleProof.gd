extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.getDisplayScale() (N2612):
	# Renderer.java:517-518:
	# public float getDisplayScale(){
	# return camerascale;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_get_display_scale_state(2.75)
	proof["display_scale_is_camera_scale"] = result.get("display_scale") == 2.75
	proof["display_scale_is_float"] = typeof(result.get("display_scale")) == TYPE_FLOAT
	var negative: Dictionary = state.source_renderer_get_display_scale_state(-1.5)
	proof["display_scale_negative_passes_through"] = negative.get("display_scale") == -1.5
	var zero: Dictionary = state.source_renderer_get_display_scale_state(0.0)
	proof["display_scale_zero"] = zero.get("display_scale") == 0.0
	proof["display_scale_returns_one_key_envelope"] = result.size() == 1 and result.has("display_scale")
	proof["display_scale_result_has_display_scale_key"] = result.has("display_scale")
	var again: Dictionary = state.source_renderer_get_display_scale_state(2.75)
	proof["display_scale_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_get_display_scale_state(2.75)
	proof["display_scale_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererGetDisplayScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
