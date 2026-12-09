extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.set(Item, int) (N2624):
	# ItemStack.set(Item, int) (ItemStack.java:25-29):
	#     public ItemStack set(Item item, int amount){
	#         this.item = item;
	#         this.amount = amount;
	#         return this;
	#     }
	# Java MUTATES the receiver and returns this --
	# in the data frame, a FRESH top-level
	# Dictionary {"item": <name>, "amount": <int>}
	# built from the two precomputed inputs (the
	# N2457/N2498 Dictionary model). The mutation is
	# unobservable in the value frame (the C8-25 G5
	# decision), so set takes no stack input at all.
	# The proof drives the function with synthetic
	# frames (no live game state) and pins every
	# branch.
	# TRAP (int, not float): Dictionary equality in
	# Godot 4 is type-strict -- the amount is a real
	# int, not a float. TRAP (ctor guard not modeled):
	# the ItemStack ctor null-guard (ItemStack.java:14,
	# item null -> Items.copper) does NOT fire in the
	# set frame -- the input is a valid item name, so
	# the guard is never modeled here.

	# A copper stack of 5 carries both fields.
	var stack: Dictionary = registry_state.source_item_stack_set_state("copper", 5).get("stack")
	proof["set_carries_item_and_amount"] = stack.size() == 2 and stack.get("item") == "copper" and stack.get("amount") == 5

	# Amount 0 sets as a real int 0.
	var zero_stack: Dictionary = registry_state.source_item_stack_set_state("lead", 0).get("stack")
	proof["set_amount_zero_is_int"] = zero_stack.get("amount") == 0 and typeof(zero_stack.get("amount")) == TYPE_INT

	# The item is a real String and the amount a real
	# int in all cases (Dictionary equality is
	# type-strict).
	proof["set_item_is_string_amount_is_int"] = typeof(stack.get("item")) == TYPE_STRING and typeof(stack.get("amount")) == TYPE_INT and typeof(zero_stack.get("item")) == TYPE_STRING and typeof(zero_stack.get("amount")) == TYPE_INT

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_set_state("copper", 5)
	proof["set_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stack")

	# Repeated calls with the same input agree.
	var again: Dictionary = registry_state.source_item_stack_set_state("copper", 5).get("stack")
	proof["set_stateless_across_calls"] = again == stack

	# Both fields are replaced at once.
	var replaced: Dictionary = registry_state.source_item_stack_set_state("titanium", 3).get("stack")
	proof["set_replaces_both_fields"] = replaced.get("item") == "titanium" and replaced.get("amount") == 3

	# A negative amount is kept verbatim (Java sets
	# it with no guard).
	var negative: Dictionary = registry_state.source_item_stack_set_state("copper", -2).get("stack")
	proof["set_negative_amount_preserved"] = negative.get("amount") == -2 and typeof(negative.get("amount")) == TYPE_INT

	# The stack carries exactly the two fields.
	proof["set_stack_has_two_keys"] = stack.size() == 2 and stack.has("item") and stack.has("amount")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
