extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadStack.toString() (N2601):
	# PayloadStack.toString() (PayloadStack.java:50-55):
	#     public String toString(){
	#         return "BlockStack{" +
	#         "item=" + item +
	#         ", amount=" + amount +
	#         '}';
	#     }
	# The class was renamed from BlockStack to
	# PayloadStack but the toString keeps the legacy
	# "BlockStack{" literal -- this proof pins the
	# legacy literal, it is NOT corrected to the
	# class name. The item is an UnlockableContent
	# printed through MappableContent.toString() =
	# name (twin-pending N1784, NOT ported here), so
	# the frame carries the precomputed content name
	# plus the int amount -- the proof drives the
	# function with synthetic frames (no live game
	# state) and pins every branch.

	# The default-shaped router stack renders with
	# the legacy literal.
	proof["to_string_router_one"] = registry_state.source_payload_stack_to_string_state("router", 1).get("to_string") == "BlockStack{item=router, amount=1}"

	# TRAP (legacy literal): the rendered string
	# starts with the OLD class name and never
	# mentions the new one.
	var rendered: String = registry_state.source_payload_stack_to_string_state("router", 1).get("to_string")
	proof["to_string_keeps_legacy_block_stack_literal"] = rendered.begins_with("BlockStack{") and not rendered.contains("PayloadStack")

	# Amount 0 renders as plain 0.
	proof["to_string_amount_zero"] = registry_state.source_payload_stack_to_string_state("conveyor", 0).get("to_string") == "BlockStack{item=conveyor, amount=0}"

	# A larger amount renders as plain digits.
	proof["to_string_large_amount"] = registry_state.source_payload_stack_to_string_state("sorter", 250).get("to_string") == "BlockStack{item=sorter, amount=250}"

	# The result is a real String (Dictionary
	# equality is type-strict, so check the type).
	proof["to_string_result_is_string"] = typeof(rendered) == TYPE_STRING

	# The item name passes through verbatim,
	# hyphens included.
	proof["to_string_item_name_verbatim"] = registry_state.source_payload_stack_to_string_state("titanium-conveyor", 7).get("to_string") == "BlockStack{item=titanium-conveyor, amount=7}"

	# The result carries exactly the one envelope key.
	var one_key_result: Dictionary = registry_state.source_payload_stack_to_string_state("router", 1)
	proof["to_string_returns_one_key_envelope"] = one_key_result.size() == 1 and one_key_result.has("to_string")

	# Repeated calls with the same input agree.
	proof["to_string_stateless_across_calls"] = registry_state.source_payload_stack_to_string_state("router", 1) == one_key_result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadStackToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
