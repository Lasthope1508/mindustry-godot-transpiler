extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.equals(ItemStack) (N2585):
	# ItemStack.equals(ItemStack) (ItemStack.java:35-37):
	#     public boolean equals(ItemStack other){
	#         return other != null && other.item == item && other.amount == amount;
	#     }
	# A pure predicate: the item compared by identity
	# in Java, by content name in the data frame
	# (content is unique by name), and the amount by
	# int ==. The type guard comes first (the N2457
	# precedent): a null or non-Dictionary other is
	# never equal, because `==` against a
	# non-Dictionary is an invalid operation in
	# GDScript. The proof drives the function with
	# synthetic frames (no live game state) and pins
	# every branch.
	# TRAP (typed overload only): equals(Object)
	# (ItemStack.java:77-79, with a `this == o`
	# shortcut) is a DIFFERENT method -- it is NOT
	# ported here. TRAP (int, not float): Dictionary
	# equality in Godot 4 is type-strict -- the amount
	# is compared as a real int.

	# Identical fields are equal, in a one-key
	# envelope.
	var base: Dictionary = {"item": "copper", "amount": 5}
	var identical: Dictionary = {"item": "copper", "amount": 5}
	var identical_result: Dictionary = registry_state.source_item_stack_equals_state(base, identical)
	proof["equals_identical_fields_true"] = identical_result.get("equals") == true and identical_result.size() == 1

	# A stack equals itself.
	proof["equals_same_dict_true"] = registry_state.source_item_stack_equals_state(base, base).get("equals") == true

	# Null and wrong types are never equal.
	proof["equals_null_and_wrong_type_false"] = registry_state.source_item_stack_equals_state(base, null).get("equals") == false and registry_state.source_item_stack_equals_state(base, "copper").get("equals") == false and registry_state.source_item_stack_equals_state(base, 42).get("equals") == false and registry_state.source_item_stack_equals_state(base, ["copper"]).get("equals") == false

	# A different item is not equal.
	var item_diff: Dictionary = {"item": "lead", "amount": 5}
	proof["equals_item_diff_false"] = registry_state.source_item_stack_equals_state(base, item_diff).get("equals") == false

	# A different amount is not equal.
	var amount_diff: Dictionary = {"item": "copper", "amount": 6}
	proof["equals_amount_diff_false"] = registry_state.source_item_stack_equals_state(base, amount_diff).get("equals") == false

	# Amount 0 matches 0 and not 5.
	var zero_base: Dictionary = {"item": "copper", "amount": 0}
	proof["equals_amount_zero_matches"] = registry_state.source_item_stack_equals_state(zero_base, {"item": "copper", "amount": 0}).get("equals") == true and registry_state.source_item_stack_equals_state(zero_base, {"item": "copper", "amount": 5}).get("equals") == false

	# A missing amount defaults to 0 (the N2457/N2496
	# missing-key model): it equals a 0-amount stack
	# and not a 5-amount stack.
	proof["equals_missing_amount_defaults_zero"] = registry_state.source_item_stack_equals_state(zero_base, {"item": "copper"}).get("equals") == true and registry_state.source_item_stack_equals_state(base, {"item": "copper"}).get("equals") == false

	# The result is a one-key envelope carrying a real
	# bool (not int).
	var bool_result: Dictionary = registry_state.source_item_stack_equals_state(base, identical)
	proof["equals_returns_bool_one_key_envelope"] = bool_result.size() == 1 and bool_result.has("equals") and typeof(bool_result.get("equals")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackEqualsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
