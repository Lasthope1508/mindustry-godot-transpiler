extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LiquidStack.equals(Object) (N2746, core/src/mindustry/type/LiquidStack.java)
	var stack: Dictionary = {"liquid": "water", "amount": 2.5}
	var zero: float = 0.0
	var neg_zero: float = -zero
	proof["liquid_stack_equals_object_identity"] = state.source_liquid_stack_equals_object_state(stack, null, true).get("equals") == true
	proof["liquid_stack_equals_object_equal"] = state.source_liquid_stack_equals_object_state(stack, {"kind": "liquid_stack", "liquid": "water", "amount": 2.5}, false).get("equals") == true
	proof["liquid_stack_equals_object_amount_diff"] = state.source_liquid_stack_equals_object_state(stack, {"kind": "liquid_stack", "liquid": "water", "amount": 2.6}, false).get("equals") == false
	proof["liquid_stack_equals_object_liquid_diff"] = state.source_liquid_stack_equals_object_state(stack, {"kind": "liquid_stack", "liquid": "oil", "amount": 2.5}, false).get("equals") == false
	proof["liquid_stack_equals_object_wrong_kind"] = state.source_liquid_stack_equals_object_state(stack, {"kind": "item_stack", "liquid": "water", "amount": 2.5}, false).get("equals") == false
	proof["liquid_stack_equals_object_null_other"] = state.source_liquid_stack_equals_object_state(stack, null, false).get("equals") == false
	proof["liquid_stack_equals_object_nan_amount"] = state.source_liquid_stack_equals_object_state({"liquid": "water", "amount": NAN}, {"kind": "liquid_stack", "liquid": "water", "amount": NAN}, false).get("equals") == false
	proof["liquid_stack_equals_object_neg_zero"] = state.source_liquid_stack_equals_object_state({"liquid": "water", "amount": neg_zero}, {"kind": "liquid_stack", "liquid": "water", "amount": zero}, false).get("equals") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LiquidStackEqualsObjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
