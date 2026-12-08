extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.getLandTime() (N2612):
	# Renderer.java:544-545:
	# public float getLandTime(){
	# return landTime;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_get_land_time_state(4.5)
	proof["land_time_is_input"] = result.get("land_time") == 4.5
	proof["land_time_is_float"] = typeof(result.get("land_time")) == TYPE_FLOAT
	var zero: Dictionary = state.source_renderer_get_land_time_state(0.0)
	proof["land_time_zero"] = zero.get("land_time") == 0.0
	var negative: Dictionary = state.source_renderer_get_land_time_state(-0.5)
	proof["land_time_negative_passes_through"] = negative.get("land_time") == -0.5
	proof["land_time_returns_one_key_envelope"] = result.size() == 1 and result.has("land_time")
	proof["land_time_result_has_land_time_key"] = result.has("land_time")
	var again: Dictionary = state.source_renderer_get_land_time_state(4.5)
	proof["land_time_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_get_land_time_state(4.5)
	proof["land_time_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererGetLandTimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
