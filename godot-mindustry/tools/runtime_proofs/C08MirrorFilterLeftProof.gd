extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MirrorFilter.left(Vec2, Vec2, Vec2) (N2613):
	# MirrorFilter.java:92-93:
	# boolean left(Vec2 a, Vec2 b, Vec2 c){
	# return ((b.x - a.x)*(c.y - a.y) > (b.y - a.y)*(c.x - a.x));
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_mirror_filter_left_state(0.0, 0.0, 4.0, 0.0, 1.0, 2.0)
	proof["left_true_when_c_left_of_ab"] = result.get("left") == true
	var right: Dictionary = state.source_mirror_filter_left_state(0.0, 0.0, 4.0, 0.0, 1.0, -2.0)
	proof["left_false_when_c_right_of_ab"] = right.get("left") == false
	var collinear: Dictionary = state.source_mirror_filter_left_state(0.0, 0.0, 4.0, 0.0, 8.0, 0.0)
	proof["left_false_when_collinear"] = collinear.get("left") == false
	proof["left_is_bool"] = typeof(result.get("left")) == TYPE_BOOL
	proof["left_returns_one_key_envelope"] = result.size() == 1 and result.has("left")
	proof["left_result_has_left_key"] = result.has("left")
	var again: Dictionary = state.source_mirror_filter_left_state(0.0, 0.0, 4.0, 0.0, 1.0, 2.0)
	proof["left_deterministic"] = again == result
	var third: Dictionary = state.source_mirror_filter_left_state(0.0, 0.0, 4.0, 0.0, 1.0, 2.0)
	proof["left_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MirrorFilterLeftProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
