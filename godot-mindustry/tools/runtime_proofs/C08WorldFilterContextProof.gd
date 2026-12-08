extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.filterContext(Map) (N2613):
	# World.java:337-338:
	# public Context filterContext(Map map){
	# return new FilterContext(map);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_world_filter_context_state(7)
	var context: Dictionary = result.get("context")
	proof["filter_context_kind_is_filter"] = context.get("kind") == "filter"
	proof["filter_context_carries_map_id"] = context.get("map") == 7
	proof["filter_context_is_dictionary"] = typeof(result.get("context")) == TYPE_DICTIONARY
	proof["filter_context_has_exactly_two_keys"] = context.size() == 2
	proof["filter_context_returns_one_key_envelope"] = result.size() == 1 and result.has("context")
	proof["filter_context_result_has_context_key"] = result.has("context")
	var again: Dictionary = state.source_world_filter_context_state(7)
	proof["filter_context_deterministic"] = again == result
	var third: Dictionary = state.source_world_filter_context_state(7)
	proof["filter_context_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldFilterContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
