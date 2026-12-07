extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.toString() (N2601):
	# ItemStack.toString() (ItemStack.java:82-84):
	#     public String toString(){
	#         return item + ": " + amount;
	#     }
	# The item prints through Item.toString() =
	# localizedName (Item.java:114-116, ported in
	# N2584), so the frame carries the precomputed
	# localized name plus the int amount -- the proof
	# drives the function with synthetic frames (no
	# live game state) and pins every branch. The
	# amount is a real int: Java Integer.toString and
	# GD str(int) agree on plain decimal digits.

	# A copper stack renders name, colon, amount.
	proof["to_string_copper_five"] = registry_state.source_item_stack_to_string_state("Copper", 5).get("to_string") == "Copper: 5"

	# Amount 0 renders as plain 0.
	proof["to_string_amount_zero"] = registry_state.source_item_stack_to_string_state("Lead", 0).get("to_string") == "Lead: 0"

	# A negative amount renders with its minus sign.
	proof["to_string_negative_amount"] = registry_state.source_item_stack_to_string_state("Coal", -3).get("to_string") == "Coal: -3"

	# The result is a real String (Dictionary
	# equality is type-strict, so check the type).
	proof["to_string_result_is_string"] = typeof(registry_state.source_item_stack_to_string_state("Copper", 5).get("to_string")) == TYPE_STRING

	# The localized name passes through verbatim,
	# spaces included.
	proof["to_string_localized_name_verbatim"] = registry_state.source_item_stack_to_string_state("Surge Alloy", 12).get("to_string") == "Surge Alloy: 12"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_item_stack_to_string_state("Copper", 5)
	proof["to_string_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("to_string")

	# Repeated calls with the same input agree.
	proof["to_string_stateless_across_calls"] = registry_state.source_item_stack_to_string_state("Copper", 5) == one_key_result

	# A large amount renders as plain digits, no
	# grouping separators on either side.
	proof["to_string_large_amount_plain_digits"] = registry_state.source_item_stack_to_string_state("Titanium", 1234567).get("to_string") == "Titanium: 1234567"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
