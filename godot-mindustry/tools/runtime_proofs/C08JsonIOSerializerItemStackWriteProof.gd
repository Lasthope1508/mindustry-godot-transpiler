extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_serializer_item_stack_write_state(true, {"name": "copper"}, 7, "ItemStack")
	proof["happy_ops_order"] = r.get("ops") == [["write_object_start"], ["write_value", "item", {"name": "copper"}], ["write_value", "amount", 7], ["write_object_end"]]
	proof["happy_written"] = r.get("written") == {"item": {"name": "copper"}, "amount": 7}
	proof["happy_completed"] = r.get("completed") == true and r.get("error") == ""
	var n: Dictionary = state.source_json_io_serializer_item_stack_write_state(false, {"name": "copper"}, 7, "ItemStack")
	proof["null_object_start_only"] = n.get("ops") == [["write_object_start"]]
	proof["null_error_npe"] = n.get("error") == "NullPointerException" and n.get("written") == null
	proof["null_not_completed"] = n.get("completed") == false
	proof["amount_passthrough"] = r.get("written", {}).get("amount") == 7
	var neg: Dictionary = state.source_json_io_serializer_item_stack_write_state(true, null, -3, null)
	proof["negative_amount"] = neg.get("written") == {"item": null, "amount": -3} and neg.get("completed") == true
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOSerializerItemStackWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
