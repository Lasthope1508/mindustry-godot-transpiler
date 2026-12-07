extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadStack.compareTo(PayloadStack) (N2603):
	# PayloadStack.compareTo(PayloadStack) (PayloadStack.java:40-42):
	#     public int compareTo(PayloadStack stack){
	#         return item.compareTo(stack.item);
	#     }
	# The item is an UnlockableContent; neither
	# UnlockableContent nor MappableContent
	# overrides compareTo, so the call lands on
	# Content.compareTo -- the GD function
	# delegates into the GD Content.compareTo port
	# with the precomputed content ids of the two
	# stack items. The proof drives the function
	# with synthetic frames (no live game state)
	# and pins the delegation on every case.

	# A greater content id returns exactly 1.
	proof["payload_stack_compare_to_greater_returns_one"] = registry_state.source_payload_stack_compare_to_state(14, 5).get("compare_to") == 1

	# A smaller content id returns exactly -1.
	proof["payload_stack_compare_to_smaller_returns_minus_one"] = registry_state.source_payload_stack_compare_to_state(5, 14).get("compare_to") == -1

	# Equal content ids return exactly 0.
	proof["payload_stack_compare_to_equal_returns_zero"] = registry_state.source_payload_stack_compare_to_state(8, 8).get("compare_to") == 0

	# The result is a real int (Dictionary equality
	# is type-strict, so check the type).
	proof["payload_stack_compare_to_result_is_int"] = typeof(registry_state.source_payload_stack_compare_to_state(14, 5).get("compare_to")) == TYPE_INT

	# The delegate agrees with the Content.compareTo
	# port on every probed pair -- the delegation
	# is semantic, not a reimplementation.
	var pairs := [[14, 5], [5, 14], [8, 8], [-2, 7], [0, 0], [10, -4]]
	var agree := true
	for pair in pairs:
		if registry_state.source_payload_stack_compare_to_state(pair[0], pair[1]) != registry_state.source_content_compare_to_state(pair[0], pair[1]):
			agree = false
	proof["payload_stack_compare_to_matches_content_compare_to"] = agree

	# Negative ids follow the same numeric order.
	proof["payload_stack_compare_to_negative_ids_follow_order"] = registry_state.source_payload_stack_compare_to_state(-6, -2).get("compare_to") == -1 and registry_state.source_payload_stack_compare_to_state(-2, -6).get("compare_to") == 1

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_payload_stack_compare_to_state(14, 5)
	proof["payload_stack_compare_to_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("compare_to")

	# Repeated calls with the same input agree.
	proof["payload_stack_compare_to_stateless_across_calls"] = registry_state.source_payload_stack_compare_to_state(14, 5) == one_key_result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadStackCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
