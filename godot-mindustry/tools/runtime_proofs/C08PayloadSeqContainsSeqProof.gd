extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadSeq.contains(Seq) (N2627):
	# PayloadSeq.contains(Seq) (PayloadSeq.java:70-72):
	#     public boolean contains(Seq<PayloadStack> stacks){
	#         return !stacks.contains(b -> get(b.item) < b.amount);
	#     }
	# TRAP (>=, not >): holding exactly the requested amount passes
	# -- the check fails only when get < amount.

	var payloads: Dictionary = {"copper": 10, "lead": 4}

	# Every requested stack is covered.
	proof["contains_seq_all_present"] = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "copper", "amount": 5}, {"item": "lead", "amount": 4}]).get("contains") == true

	# A content that is not held at all fails the check.
	proof["contains_seq_missing_fails"] = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "titanium", "amount": 1}]).get("contains") == false

	# Holding exactly the requested amount passes (>=, not >).
	proof["contains_seq_exact_amount_passes"] = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "copper", "amount": 10}]).get("contains") == true

	# One more than held fails the check.
	proof["contains_seq_short_amount_fails"] = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "copper", "amount": 11}]).get("contains") == false

	# An empty request is always covered.
	proof["contains_seq_empty_passes"] = registry_state.source_payload_seq_contains_seq_state(payloads, []).get("contains") == true

	# One short stack fails the whole request.
	proof["contains_seq_one_short_fails_all"] = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "copper", "amount": 5}, {"item": "lead", "amount": 5}]).get("contains") == false

	# The value is a real bool, not an int.
	var result: Dictionary = registry_state.source_payload_seq_contains_seq_state(payloads, [{"item": "copper", "amount": 5}])
	proof["contains_seq_returns_bool"] = typeof(result.get("contains")) == TYPE_BOOL

	# The result carries exactly the one envelope key.
	proof["contains_seq_result_has_key"] = result.size() == 1 and result.has("contains")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadSeqContainsSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
