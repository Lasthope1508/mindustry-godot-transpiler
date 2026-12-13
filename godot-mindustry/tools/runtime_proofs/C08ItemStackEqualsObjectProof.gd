extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemStack.equals(Object) (N2746, core/src/mindustry/type/ItemStack.java)
	var stack: Dictionary = {"item": "copper", "amount": 5}
	proof["item_stack_equals_object_identity"] = state.source_item_stack_equals_object_state(stack, null, true).get("equals") == true
	proof["item_stack_equals_object_equal"] = state.source_item_stack_equals_object_state(stack, {"kind": "item_stack", "item": "copper", "amount": 5}, false).get("equals") == true
	proof["item_stack_equals_object_amount_diff"] = state.source_item_stack_equals_object_state(stack, {"kind": "item_stack", "item": "copper", "amount": 6}, false).get("equals") == false
	proof["item_stack_equals_object_item_diff"] = state.source_item_stack_equals_object_state(stack, {"kind": "item_stack", "item": "lead", "amount": 5}, false).get("equals") == false
	proof["item_stack_equals_object_wrong_kind"] = state.source_item_stack_equals_object_state(stack, {"kind": "payload_stack", "item": "copper", "amount": 5}, false).get("equals") == false
	proof["item_stack_equals_object_null_other"] = state.source_item_stack_equals_object_state(stack, null, false).get("equals") == false
	proof["item_stack_equals_object_non_dict"] = state.source_item_stack_equals_object_state(stack, 42, false).get("equals") == false
	proof["item_stack_equals_object_no_kind"] = state.source_item_stack_equals_object_state(stack, {"item": "copper", "amount": 5}, false).get("equals") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemStackEqualsObjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
