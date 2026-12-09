extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.mult(ItemStack[], float) (N2624):
	# ItemStack.mult(ItemStack[], float)
	# (ItemStack.java:39-45):
	#     public static ItemStack[] mult(ItemStack[] stacks, float amount){
	#         var copy = new ItemStack[stacks.length];
	#         for(int i = 0; i < copy.length; i++){
	#             copy[i] = new ItemStack(stacks[i].item, Mathf.round(stacks[i].amount * amount));
	#         }
	#         return copy;
	#     }
	# A NEW array of fresh stack Dictionaries, each
	# amount scaled by the factor and rounded with
	# arc Mathf.round -- in the data frame, GD roundi
	# on the float product (the N2457/N2498
	# Dictionary model). The proof drives the function
	# with synthetic frames (no live game state) and
	# pins every branch.
	# TRAP (round, not floor): arc Mathf.round rounds
	# half up, and GD roundi rounds half away from
	# zero -- the two agree for the positive amounts
	# pinned here. TRAP (int, not float): Dictionary
	# equality in Godot 4 is type-strict -- every
	# amount is a real int.

	# Amounts scale by the factor.
	var stacks: Array = [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}]
	var scaled: Array = registry_state.source_item_stack_mult_state(stacks, 2.0).get("stacks")
	proof["mult_scales_amounts"] = scaled.size() == 2 and scaled[0].get("amount") == 20 and scaled[1].get("amount") == 10

	# A half rounds up (arc Mathf.round == GD roundi
	# for positive amounts: 5 * 0.5 = 2.5 -> 3).
	var half: Array = registry_state.source_item_stack_mult_state([{"item": "copper", "amount": 5}], 0.5).get("stacks")
	proof["mult_rounds_half_up"] = half.size() == 1 and half[0].get("amount") == 3

	# A zero factor zeroes every amount.
	var zeroed: Array = registry_state.source_item_stack_mult_state(stacks, 0.0).get("stacks")
	proof["mult_zero_factor"] = zeroed.size() == 2 and zeroed[0].get("amount") == 0 and zeroed[1].get("amount") == 0

	# An empty array stays empty.
	var empty: Array = registry_state.source_item_stack_mult_state([], 2.0).get("stacks")
	proof["mult_empty_array"] = empty.is_empty()

	# The item names are unchanged by the scaling.
	proof["mult_preserves_items"] = scaled[0].get("item") == "copper" and scaled[1].get("item") == "lead" and half[0].get("item") == "copper"

	# Every amount is a real int (Dictionary equality
	# is type-strict).
	proof["mult_amounts_are_int"] = typeof(scaled[0].get("amount")) == TYPE_INT and typeof(scaled[1].get("amount")) == TYPE_INT and typeof(half[0].get("amount")) == TYPE_INT and typeof(zeroed[0].get("amount")) == TYPE_INT

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_mult_state(stacks, 2.0)
	proof["mult_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_item_stack_mult_state(stacks, 2.0).get("stacks")
	proof["mult_stateless_across_calls"] = again == scaled

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackMultProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
