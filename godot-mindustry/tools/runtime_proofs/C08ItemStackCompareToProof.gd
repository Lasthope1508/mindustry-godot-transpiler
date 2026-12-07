extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.compareTo(ItemStack) (N2603):
	# ItemStack.compareTo(ItemStack) (ItemStack.java:72-74):
	#     public int compareTo(ItemStack itemStack){
	#         return item.compareTo(itemStack.item);
	#     }
	# Item does NOT override compareTo, so the call
	# lands on Content.compareTo -- the GD function
	# delegates into the GD Content.compareTo port
	# with the precomputed content ids of the two
	# stack items. The proof drives the function
	# with synthetic frames (no live game state)
	# and pins the delegation on every case.

	# A greater item id returns exactly 1.
	proof["item_stack_compare_to_greater_returns_one"] = registry_state.source_item_stack_compare_to_state(9, 4).get("compare_to") == 1

	# A smaller item id returns exactly -1.
	proof["item_stack_compare_to_smaller_returns_minus_one"] = registry_state.source_item_stack_compare_to_state(4, 9).get("compare_to") == -1

	# Equal item ids return exactly 0.
	proof["item_stack_compare_to_equal_returns_zero"] = registry_state.source_item_stack_compare_to_state(6, 6).get("compare_to") == 0

	# The result is a real int (Dictionary equality
	# is type-strict, so check the type).
	proof["item_stack_compare_to_result_is_int"] = typeof(registry_state.source_item_stack_compare_to_state(9, 4).get("compare_to")) == TYPE_INT

	# The delegate agrees with the Content.compareTo
	# port on every probed pair -- the delegation
	# is semantic, not a reimplementation.
	var pairs := [[9, 4], [4, 9], [6, 6], [-3, 2], [0, 0], [12, -7]]
	var agree := true
	for pair in pairs:
		if registry_state.source_item_stack_compare_to_state(pair[0], pair[1]) != registry_state.source_content_compare_to_state(pair[0], pair[1]):
			agree = false
	proof["item_stack_compare_to_matches_content_compare_to"] = agree

	# Negative ids follow the same numeric order.
	proof["item_stack_compare_to_negative_ids_follow_order"] = registry_state.source_item_stack_compare_to_state(-8, -1).get("compare_to") == -1 and registry_state.source_item_stack_compare_to_state(-1, -8).get("compare_to") == 1

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_compare_to_state(9, 4)
	proof["item_stack_compare_to_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("compare_to")

	# Repeated calls with the same input agree.
	proof["item_stack_compare_to_stateless_across_calls"] = registry_state.source_item_stack_compare_to_state(9, 4) == one_key_result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
