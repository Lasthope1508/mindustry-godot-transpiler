extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.any() (N2609):
	# PayloadSeq.any() (PayloadSeq.java:18-20):
	#     public boolean any(){
	#         return total > 0;
	# TRAP (bool, not int): the result is a real bool (TYPE_BOOL), and
	# any() is the complement of isEmpty() -- total > 0, never total != 0
	# on a possibly-negative total (the total can only go negative through
	# a short remove, which add() still records).

	# A positive total means the sequence holds something.
	proof["any_positive_total_true"] = registry_state.source_payload_seq_any_state(3).get("any") == true

	# A zero total means it holds nothing.
	proof["any_zero_total_false"] = registry_state.source_payload_seq_any_state(0).get("any") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_any_state(3)
	proof["any_returns_one_key_envelope"] = result.size() == 1 and result.has("any")

	# The value is a real bool, not an int.
	proof["any_returns_bool_not_int"] = typeof(result.get("any")) == TYPE_BOOL

	# A large total is still just true.
	proof["any_large_total_true"] = registry_state.source_payload_seq_any_state(1000).get("any") == true

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_any_state(3)
	proof["any_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_payload_seq_any_state(3)
	proof["any_stateless_across_calls"] = third == result

	# The result carries the any key.
	proof["any_result_has_any_key"] = result.has("any")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqAnyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
