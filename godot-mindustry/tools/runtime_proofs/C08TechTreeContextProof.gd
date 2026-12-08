extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.context() (N2613):
	# TechTree.java:74-75:
	# public static @Nullable TechNode context(){
	# return context;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var node: Dictionary = {"name": "root", "depth": 0}
	var result: Dictionary = state.source_tech_tree_context_state(true, node)
	proof["context_returns_node_when_present"] = result.get("context") == node
	var absent: Dictionary = state.source_tech_tree_context_state(false, node)
	proof["context_null_when_absent"] = absent.get("context") == null
	proof["context_absent_is_nil"] = typeof(absent.get("context")) == TYPE_NIL
	proof["context_node_fields_preserved"] = result.get("context").get("name") == "root" and result.get("context").get("depth") == 0
	proof["context_returns_one_key_envelope"] = result.size() == 1 and result.has("context")
	proof["context_result_has_context_key"] = result.has("context")
	var again: Dictionary = state.source_tech_tree_context_state(true, node)
	proof["context_deterministic"] = again == result
	var third: Dictionary = state.source_tech_tree_context_state(true, node)
	proof["context_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
