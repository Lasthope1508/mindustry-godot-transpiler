extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeItemStacks(Writes, ItemStack[]) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_item_stacks_state(false, [{"is_null": false, "item_is_null": false, "item_id": 9, "amount": 30}, {"is_null": false, "item_is_null": true, "item_id": 0, "amount": 5}])
	proof["type_io_write_item_stacks_case_a"] = result.get("ops") == [["s", 2], ["s", 9], ["i", 30], ["s", -1], ["i", 5]] and result.get("throws") == false
	proof["type_io_write_item_stacks_case_b"] = state.source_type_io_write_item_stacks_state(false, []).get("ops") == [["s", 0]]
	proof["type_io_write_item_stacks_case_c"] = state.source_type_io_write_item_stacks_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_item_stacks_case_d"] = state.source_type_io_write_item_stacks_state(false, [{"is_null": false, "item_is_null": false, "item_id": 9, "amount": 30}, {"is_null": true, "item_is_null": false, "item_id": 0, "amount": 0}]) == {"ops": [["s", 2], ["s", 9], ["i", 30]], "throws": true}
	proof["type_io_write_item_stacks_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_item_stacks_deterministic"] = state.source_type_io_write_item_stacks_state(false, [{"is_null": false, "item_is_null": false, "item_id": 9, "amount": 30}, {"is_null": false, "item_is_null": true, "item_id": 0, "amount": 5}]) == result
	proof["type_io_write_item_stacks_stateless"] = state.source_type_io_write_item_stacks_state(false, [{"is_null": false, "item_is_null": false, "item_id": 9, "amount": 30}, {"is_null": false, "item_is_null": true, "item_id": 0, "amount": 5}]) == result
	var many: Array = []
	for i in range(40000):
		many.append({"is_null": false, "item_is_null": false, "item_id": 1, "amount": 1})
	var many_result: Dictionary = state.source_type_io_write_item_stacks_state(false, many)
	proof["type_io_write_item_stacks_case_e"] = many_result.get("ops")[0] == ["s", -25536] and many_result.get("ops").size() == 80001

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteItemStacksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
