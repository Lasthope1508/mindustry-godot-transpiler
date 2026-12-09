extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Renderer.isLaunching() (N2612):
	# Renderer.java:540-541:
	# public boolean isLaunching(){
	# return launching;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_renderer_is_launching_state(true)
	proof["is_launching_true"] = result.get("is_launching") == true
	var off: Dictionary = state.source_renderer_is_launching_state(false)
	proof["is_launching_false"] = off.get("is_launching") == false
	proof["is_launching_is_bool"] = typeof(result.get("is_launching")) == TYPE_BOOL
	proof["is_launching_not_null"] = result.get("is_launching") != null
	proof["is_launching_returns_one_key_envelope"] = result.size() == 1 and result.has("is_launching")
	proof["is_launching_result_has_is_launching_key"] = result.has("is_launching")
	var again: Dictionary = state.source_renderer_is_launching_state(true)
	proof["is_launching_deterministic"] = again == result
	var third: Dictionary = state.source_renderer_is_launching_state(true)
	proof["is_launching_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererIsLaunchingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
