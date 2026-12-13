extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PayloadStack.equals(Object) (N2746, core/src/mindustry/type/PayloadStack.java)
	var stack: Dictionary = {"item": "duo", "amount": 3}
	proof["payload_stack_equals_object_identity"] = state.source_payload_stack_equals_object_state(stack, null, true).get("equals") == true
	proof["payload_stack_equals_object_equal"] = state.source_payload_stack_equals_object_state(stack, {"kind": "payload_stack", "item": "duo", "amount": 3}, false).get("equals") == true
	proof["payload_stack_equals_object_amount_diff"] = state.source_payload_stack_equals_object_state(stack, {"kind": "payload_stack", "item": "duo", "amount": 4}, false).get("equals") == false
	proof["payload_stack_equals_object_item_diff"] = state.source_payload_stack_equals_object_state(stack, {"kind": "payload_stack", "item": "scatter", "amount": 3}, false).get("equals") == false
	proof["payload_stack_equals_object_wrong_kind"] = state.source_payload_stack_equals_object_state(stack, {"kind": "item_stack", "item": "duo", "amount": 3}, false).get("equals") == false
	proof["payload_stack_equals_object_null_other"] = state.source_payload_stack_equals_object_state(stack, null, false).get("equals") == false
	proof["payload_stack_equals_object_non_dict"] = state.source_payload_stack_equals_object_state(stack, "duo", false).get("equals") == false
	proof["payload_stack_equals_object_no_kind"] = state.source_payload_stack_equals_object_state(stack, {"item": "duo", "amount": 3}, false).get("equals") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PayloadStackEqualsObjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
