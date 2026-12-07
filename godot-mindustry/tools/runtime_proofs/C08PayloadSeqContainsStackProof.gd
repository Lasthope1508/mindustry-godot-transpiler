extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.contains(PayloadStack) (N2609):
	# PayloadSeq.contains(PayloadStack) (PayloadSeq.java:82-84):
	#     public boolean contains(PayloadStack stack){
	#         return get(stack.item) >= stack.amount;
	# TRAP (stack Dictionary): the stack is a Dictionary (item name +
	# amount, the N2585 model); a missing item reads as "" and a missing
	# amount reads as 0.

	# Holding at least the stack amount is true.
	var payloads: Dictionary = {"copper": 4}
	proof["contains_stack_held_enough_true"] = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "copper", "amount": 4}).get("contains") == true

	# Holding less than the stack amount is false.
	proof["contains_stack_held_short_false"] = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "copper", "amount": 5}).get("contains") == false

	# An absent item fails any positive stack amount (get returns 0).
	proof["contains_stack_absent_false"] = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "titanium", "amount": 1}).get("contains") == false

	# A stack with no amount key reads the threshold as 0, so any holding passes.
	proof["contains_stack_missing_amount_zero"] = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "copper"}).get("contains") == true

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "copper", "amount": 4})
	proof["contains_stack_returns_one_key_envelope"] = result.size() == 1 and result.has("contains")

	# The value is a real bool, not an int.
	proof["contains_stack_returns_bool_not_int"] = typeof(result.get("contains")) == TYPE_BOOL

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_contains_stack_state(payloads, {"item": "copper", "amount": 4})
	proof["contains_stack_deterministic"] = again == result

	# The result carries the contains key.
	proof["contains_stack_result_has_contains_key"] = result.has("contains")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqContainsStackProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
