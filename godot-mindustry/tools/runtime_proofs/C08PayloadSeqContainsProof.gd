extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.contains(UnlockableContent, int) (N2609):
	# PayloadSeq.contains(UnlockableContent, int) (PayloadSeq.java:74-76):
	#     public boolean contains(UnlockableContent block, int amount){
	#         return get(block) >= amount;
	# TRAP (>=, not >): holding exactly the requested amount passes, and
	# the absent branch reads 0 through the get callee -- the proof pins
	# the exact-amount boundary and the absent branch.

	# Holding at least the requested amount is true.
	var payloads: Dictionary = {"copper": 4, "lead": 10}
	proof["contains_held_enough_true"] = registry_state.source_payload_seq_contains_state(payloads, "copper", 4).get("contains") == true

	# Holding less than the requested amount is false.
	proof["contains_held_short_false"] = registry_state.source_payload_seq_contains_state(payloads, "copper", 5).get("contains") == false

	# An absent content fails any positive threshold (get returns 0).
	proof["contains_absent_false"] = registry_state.source_payload_seq_contains_state(payloads, "titanium", 1).get("contains") == false

	# Holding exactly the requested amount is true (>=, not >).
	proof["contains_exact_amount_true"] = registry_state.source_payload_seq_contains_state(payloads, "lead", 10).get("contains") == true

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_contains_state(payloads, "copper", 4)
	proof["contains_returns_one_key_envelope"] = result.size() == 1 and result.has("contains")

	# The value is a real bool, not an int.
	proof["contains_returns_bool_not_int"] = typeof(result.get("contains")) == TYPE_BOOL

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_contains_state(payloads, "copper", 4)
	proof["contains_deterministic"] = again == result

	# The result carries the contains key.
	proof["contains_result_has_contains_key"] = result.has("contains")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqContainsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
