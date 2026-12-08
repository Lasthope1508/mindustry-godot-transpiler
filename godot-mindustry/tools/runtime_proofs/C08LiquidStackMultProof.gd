extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.mult(LiquidStack[], float) (N2625):
	# LiquidStack.mult(LiquidStack[], float)
	# (LiquidStack.java:37-43):
	#     public static LiquidStack[] mult(LiquidStack[] stacks, float amount){
	#         LiquidStack[] copy = new LiquidStack[stacks.length];
	#         for(int i = 0; i < copy.length; i++){
	#             copy[i] = new LiquidStack(stacks[i].liquid, stacks[i].amount * amount);
	#         }
	#         return copy;
	#     }
	# A NEW array of fresh stack Dictionaries, each
	# amount scaled by the factor with a PLAIN float
	# multiplication -- NO rounding (unlike the
	# ItemStack.mult of N2624). The proof drives the
	# function with synthetic frames (no live game
	# state) and pins every branch.
	# TRAP (float, not int): Dictionary equality in
	# Godot 4 is type-strict -- every amount is a
	# real float, so amounts are compared with
	# is_equal_approx, never ==.

	# Amounts scale by the factor.
	var stacks: Array = [{"liquid": "water", "amount": 2.5}, {"liquid": "oil", "amount": 1.0}]
	var scaled: Array = registry_state.source_liquid_stack_mult_state(stacks, 2.0).get("stacks")
	proof["mult_scales_amounts"] = scaled.size() == 2 and is_equal_approx(float(scaled[0].get("amount")), 5.0) and is_equal_approx(float(scaled[1].get("amount")), 2.0)

	# No rounding: 2.5 * 0.5 = 1.25 exactly, not
	# the roundi result 1 the ItemStack frame gives.
	var half: Array = registry_state.source_liquid_stack_mult_state([{"liquid": "water", "amount": 2.5}], 0.5).get("stacks")
	proof["mult_no_rounding"] = half.size() == 1 and is_equal_approx(float(half[0].get("amount")), 1.25)

	# A zero factor zeroes every amount.
	var zeroed: Array = registry_state.source_liquid_stack_mult_state(stacks, 0.0).get("stacks")
	proof["mult_zero_factor"] = zeroed.size() == 2 and is_equal_approx(float(zeroed[0].get("amount")), 0.0) and is_equal_approx(float(zeroed[1].get("amount")), 0.0)

	# An empty array stays empty.
	var empty: Array = registry_state.source_liquid_stack_mult_state([], 2.0).get("stacks")
	proof["mult_empty_array"] = empty.is_empty()

	# The liquid names are unchanged by the scaling.
	proof["mult_preserves_liquids"] = scaled[0].get("liquid") == "water" and scaled[1].get("liquid") == "oil" and half[0].get("liquid") == "water"

	# Every amount is a real float (Dictionary
	# equality is type-strict).
	proof["mult_amounts_are_float"] = typeof(scaled[0].get("amount")) == TYPE_FLOAT and typeof(scaled[1].get("amount")) == TYPE_FLOAT and typeof(half[0].get("amount")) == TYPE_FLOAT and typeof(zeroed[0].get("amount")) == TYPE_FLOAT

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_liquid_stack_mult_state(stacks, 2.0)
	proof["mult_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("stacks")

	# Repeated calls with the same input agree.
	var again: Array = registry_state.source_liquid_stack_mult_state(stacks, 2.0).get("stacks")
	proof["mult_stateless_across_calls"] = again == scaled

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackMultProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
