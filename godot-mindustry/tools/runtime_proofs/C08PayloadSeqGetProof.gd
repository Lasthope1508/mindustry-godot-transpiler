extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.get(UnlockableContent) (N2609):
	# PayloadSeq.get(UnlockableContent) (PayloadSeq.java:66-68):
	#     public int get(UnlockableContent block){
	#         return payloads.get(block);
	# TRAP (absent reads 0, not null): ObjectIntMap.get returns 0 for a
	# missing key, so the absent branch is the int 0 -- the proof pins it.

	# A present content returns its stored amount.
	var payloads: Dictionary = {"copper": 10, "lead": 4}
	proof["get_present_returns_amount"] = registry_state.source_payload_seq_get_state(payloads, "copper").get("amount") == 10

	# An absent content returns 0, never null -- ObjectIntMap.get defaults to 0.
	proof["get_absent_returns_zero"] = registry_state.source_payload_seq_get_state(payloads, "titanium").get("amount") == 0

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_payload_seq_get_state(payloads, "copper")
	proof["get_returns_one_key_envelope"] = result.size() == 1 and result.has("amount")

	# The value is a real int, not a float.
	proof["get_returns_int_not_float"] = typeof(result.get("amount")) == TYPE_INT

	# A present content with amount 0 still returns 0 without error.
	proof["get_zero_amount_present"] = registry_state.source_payload_seq_get_state({"copper": 0}, "copper").get("amount") == 0

	# The function reads no state, so repeated calls agree exactly.
	var again: Dictionary = registry_state.source_payload_seq_get_state(payloads, "copper")
	proof["get_deterministic"] = again == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = registry_state.source_payload_seq_get_state(payloads, "copper")
	proof["get_stateless_across_calls"] = third == result

	# The result carries the amount key.
	proof["get_result_has_amount_key"] = result.has("amount")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
