extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.list(Object...) (N2625):
	# LiquidStack.list(Object...)
	# (LiquidStack.java:53-59):
	#     public static Seq<LiquidStack> list(Object... items){
	#         Seq<LiquidStack> stacks = new Seq<>(items.length / 2);
	#         for(int i = 0; i < items.length; i += 2){
	#             stacks.add(new LiquidStack((Liquid)items[i], ((Number)items[i + 1]).floatValue()));
	#         }
	#         return stacks;
	#     }
	# The GD frame does not distinguish Seq from a
	# plain array, so list has the same shape as
	# with -- the varargs arrive precomputed as a
	# flat Array [name, amount, ...] and come out as
	# an Array of fresh stack Dictionaries {"liquid":
	# <name>, "amount": <float>} (the N2457/N2498
	# Dictionary model) -- but it is a separate GD
	# function because it is a different Java method.
	# The proof drives the function with synthetic
	# frames (no live game state) and pins every
	# branch.
	# TRAP (float, not int): every amount is a real
	# float (Number.floatValue), so amounts are
	# compared with is_equal_approx, never ==.

	# Flat pairs build stacks in order.
	var pairs: Array = ["water", 2.5, "oil", 1.0]
	var stacks: Array = registry_state.source_liquid_stack_list_state(pairs).get("stacks")
	proof["list_builds_stacks"] = stacks.size() == 2 and stacks[0].get("liquid") == "water" and is_equal_approx(float(stacks[0].get("amount")), 2.5) and stacks[1].get("liquid") == "oil" and is_equal_approx(float(stacks[1].get("amount")), 1.0)

	# A single pair builds a single stack.
	var single: Array = registry_state.source_liquid_stack_list_state(["slag", 0.25]).get("stacks")
	proof["list_single_pair"] = single.size() == 1 and single[0].get("liquid") == "slag" and is_equal_approx(float(single[0].get("amount")), 0.25)

	# Empty pairs build an empty array.
	var empty: Array = registry_state.source_liquid_stack_list_state([]).get("stacks")
	proof["list_empty_pairs"] = empty.is_empty()

	# The pair order is preserved in the output.
	proof["list_preserves_order"] = stacks[0].get("liquid") == "water" and stacks[1].get("liquid") == "oil"

	# Every amount is a real float (Dictionary
	# equality is type-strict).
	proof["list_amounts_are_float"] = typeof(stacks[0].get("amount")) == TYPE_FLOAT and typeof(stacks[1].get("amount")) == TYPE_FLOAT and typeof(single[0].get("amount")) == TYPE_FLOAT

	# An int amount in the pairs is converted to a
	# real float by float().
	var converted: Array = registry_state.source_liquid_stack_list_state(["water", 3]).get("stacks")
	proof["list_converts_int_amounts"] = converted.size() == 1 and typeof(converted[0].get("amount")) == TYPE_FLOAT and is_equal_approx(float(converted[0].get("amount")), 3.0)

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_liquid_stack_list_state(pairs)
	proof["list_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_liquid_stack_list_state(pairs).get("stacks")
	proof["list_stateless_across_calls"] = again == stacks

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
