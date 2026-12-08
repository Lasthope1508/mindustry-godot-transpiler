extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.landScale() (N2612):
	# Renderer.java:261-262:
	# public float landScale(){
	# return landTime > 0 ? camerascale : 1f;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_land_scale_state(2.0, 3.5)
	proof["land_scale_is_camera_scale_when_positive"] = result.get("land_scale") == 3.5
	var zero: Dictionary = state.source_renderer_land_scale_state(0.0, 3.5)
	proof["land_scale_is_one_when_zero"] = zero.get("land_scale") == 1.0
	var negative: Dictionary = state.source_renderer_land_scale_state(-2.0, 3.5)
	proof["land_scale_is_one_when_negative"] = negative.get("land_scale") == 1.0
	proof["land_scale_is_float"] = typeof(result.get("land_scale")) == TYPE_FLOAT
	proof["land_scale_returns_one_key_envelope"] = result.size() == 1 and result.has("land_scale")
	proof["land_scale_result_has_land_scale_key"] = result.has("land_scale")
	var again: Dictionary = state.source_renderer_land_scale_state(2.0, 3.5)
	proof["land_scale_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_land_scale_state(2.0, 3.5)
	proof["land_scale_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererLandScaleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
