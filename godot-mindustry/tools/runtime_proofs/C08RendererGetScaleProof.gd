extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.getScale() (N2612):
	# Renderer.java:531-532:
	# public float getScale(){
	# return targetscale;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_get_scale_state(1.25)
	proof["scale_is_target_scale"] = result.get("scale") == 1.25
	proof["scale_is_float"] = typeof(result.get("scale")) == TYPE_FLOAT
	var large: Dictionary = state.source_renderer_get_scale_state(8.0)
	proof["scale_large_value_passes_through"] = large.get("scale") == 8.0
	proof["scale_not_null"] = result.get("scale") != null
	proof["scale_returns_one_key_envelope"] = result.size() == 1 and result.has("scale")
	proof["scale_result_has_scale_key"] = result.has("scale")
	var again: Dictionary = state.source_renderer_get_scale_state(1.25)
	proof["scale_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_get_scale_state(1.25)
	proof["scale_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererGetScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
