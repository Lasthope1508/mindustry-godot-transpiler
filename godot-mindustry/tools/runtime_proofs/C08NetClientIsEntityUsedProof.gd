extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.isEntityUsed(int) (N2612):
	# NetClient.java:738-739:
	# public boolean isEntityUsed(int id){
	# return removed.contains(id);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.

	var result: Dictionary = state.source_net_client_is_entity_used_state([5, 9, 12], 9)
	proof["is_used_true_when_present"] = result.get("is_used") == true
	var absent: Dictionary = state.source_net_client_is_entity_used_state([5, 9], 7)
	proof["is_used_false_when_absent"] = absent.get("is_used") == false
	var empty: Dictionary = state.source_net_client_is_entity_used_state([], 5)
	proof["is_used_false_when_empty"] = empty.get("is_used") == false
	proof["is_used_is_bool"] = typeof(result.get("is_used")) == TYPE_BOOL
	proof["is_used_returns_one_key_envelope"] = result.size() == 1 and result.has("is_used")
	proof["is_used_result_has_is_used_key"] = result.has("is_used")
	var again: Dictionary = state.source_net_client_is_entity_used_state([5, 9, 12], 9)
	proof["is_used_deterministic"] = again == result
	var third: Dictionary = state.source_net_client_is_entity_used_state([5, 9, 12], 9)
	proof["is_used_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientIsEntityUsedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
