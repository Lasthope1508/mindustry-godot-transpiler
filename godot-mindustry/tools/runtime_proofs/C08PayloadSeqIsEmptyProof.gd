extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.isEmpty() (N2609):
	# PayloadSeq.isEmpty() (PayloadSeq.java:14-16):
	#     public boolean isEmpty(){
	#         return total == 0;
	# TRAP (bool, not int): the result is a real bool (TYPE_BOOL), and
	# the empty branch is total == 0, never a null check.

	# A zero total means the sequence is empty.
	proof["is_empty_zero_total_true"] = registry_state.source_payload_seq_is_empty_state(0).get("is_empty") == true

	# Any positive total means it is not empty.
	proof["is_empty_nonzero_total_false"] = registry_state.source_payload_seq_is_empty_state(5).get("is_empty") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_is_empty_state(0)
	proof["is_empty_returns_one_key_envelope"] = result.size() == 1 and result.has("is_empty")

	# The value is a real bool, not an int.
	proof["is_empty_returns_bool_not_int"] = typeof(result.get("is_empty")) == TYPE_BOOL

	# A total of 1 is already non-empty.
	proof["is_empty_positive_total_false"] = registry_state.source_payload_seq_is_empty_state(1).get("is_empty") == false

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_is_empty_state(0)
	proof["is_empty_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_payload_seq_is_empty_state(0)
	proof["is_empty_stateless_across_calls"] = third == result

	# The result carries the is_empty key.
	proof["is_empty_result_has_is_empty_key"] = result.has("is_empty")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqIsEmptyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
