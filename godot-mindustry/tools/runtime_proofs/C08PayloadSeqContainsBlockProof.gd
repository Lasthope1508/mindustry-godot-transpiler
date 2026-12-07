extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.contains(UnlockableContent) (N2609):
	# PayloadSeq.contains(UnlockableContent) (PayloadSeq.java:78-80):
	#     public boolean contains(UnlockableContent block){
	#         return get(block) >= 1;
	# TRAP (>= 1, not >= 0): a present content with amount 0 is false --
	# the threshold is 1, so presence means a positive amount.

	# A present content with a positive amount is true.
	var payloads: Dictionary = {"copper": 1, "lead": 0}
	proof["contains_block_present_true"] = registry_state.source_payload_seq_contains_block_state(payloads, "copper").get("contains") == true

	# An absent content is false (get returns 0).
	proof["contains_block_absent_false"] = registry_state.source_payload_seq_contains_block_state(payloads, "titanium").get("contains") == false

	# A present content with amount 0 is false (>= 1, not >= 0).
	proof["contains_block_zero_amount_false"] = registry_state.source_payload_seq_contains_block_state(payloads, "lead").get("contains") == false

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_contains_block_state(payloads, "copper")
	proof["contains_block_returns_one_key_envelope"] = result.size() == 1 and result.has("contains")

	# The value is a real bool, not an int.
	proof["contains_block_returns_bool_not_int"] = typeof(result.get("contains")) == TYPE_BOOL

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_contains_block_state(payloads, "copper")
	proof["contains_block_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_payload_seq_contains_block_state(payloads, "copper")
	proof["contains_block_stateless_across_calls"] = third == result

	# The result carries the contains key.
	proof["contains_block_result_has_contains_key"] = result.has("contains")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqContainsBlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
