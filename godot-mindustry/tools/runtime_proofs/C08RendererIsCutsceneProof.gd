extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.isCutscene() (N2612):
	# Renderer.java:257-258:
	# public boolean isCutscene(){
	# return landTime > 0;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_is_cutscene_state(2.5)
	proof["is_cutscene_true_when_land_time_positive"] = result.get("is_cutscene") == true
	proof["is_cutscene_is_bool"] = typeof(result.get("is_cutscene")) == TYPE_BOOL
	var zero: Dictionary = state.source_renderer_is_cutscene_state(0.0)
	proof["is_cutscene_false_when_zero"] = zero.get("is_cutscene") == false
	var negative: Dictionary = state.source_renderer_is_cutscene_state(-1.0)
	proof["is_cutscene_false_when_negative"] = negative.get("is_cutscene") == false
	proof["is_cutscene_returns_one_key_envelope"] = result.size() == 1 and result.has("is_cutscene")
	proof["is_cutscene_result_has_is_cutscene_key"] = result.has("is_cutscene")
	var again: Dictionary = state.source_renderer_is_cutscene_state(2.5)
	proof["is_cutscene_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_is_cutscene_state(2.5)
	proof["is_cutscene_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererIsCutsceneProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
