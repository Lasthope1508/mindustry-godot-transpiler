extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_item_stack_read_state("copper", 30, "ItemStack")
	proof["result_shape"] = r.get("result") == {"type": "ItemStack", "item": "copper", "amount": 30}
	proof["op_order"] = r.get("ops") == [["get_serializer", "Item"], ["serializer_read", "item"], ["get_int", "amount"], ["new_item_stack", "copper", 30]]
	proof["completed"] = r.get("completed") == true
	proof["zero_amount"] = state.source_json_io_serializer_item_stack_read_state("copper", 0, null).get("result").get("amount") == 0
	proof["negative_amount"] = state.source_json_io_serializer_item_stack_read_state("copper", -5, null).get("result").get("amount") == -5
	proof["null_item_kept"] = state.source_json_io_serializer_item_stack_read_state(null, 1, null).get("result").get("item") == null
	proof["type_ignored"] = state.source_json_io_serializer_item_stack_read_state("lead", 2, "Other").get("result").get("item") == "lead"
	proof["amount_verbatim"] = state.source_json_io_serializer_item_stack_read_state("copper", 2147483647, null).get("result").get("amount") == 2147483647
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerItemStackReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
