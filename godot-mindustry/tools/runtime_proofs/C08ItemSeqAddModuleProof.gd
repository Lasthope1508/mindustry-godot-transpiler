extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.add(ItemModule) (N2724, core/src/mindustry/type/ItemSeq.java)
	var values: Array = [1, 2, 3]
	var r: Dictionary = state.source_item_seq_add_module_state(values, 6, [{"item_id": 0, "amount": 4}, {"item_id": 2, "amount": 5}])
	proof["item_seq_add_module_values"] = r.get("values") == [5, 2, 8]
	proof["item_seq_add_module_total"] = r.get("total") == 15
	proof["item_seq_add_module_empty"] = state.source_item_seq_add_module_state([1, 2], 3, []).get("values") == [1, 2]
	proof["item_seq_add_module_repeat_accumulates"] = state.source_item_seq_add_module_state([0], 0, [{"item_id": 0, "amount": 2}, {"item_id": 0, "amount": 3}]).get("values") == [5]
	proof["item_seq_add_module_negative"] = state.source_item_seq_add_module_state([1], 1, [{"item_id": 0, "amount": -4}]).get("total") == -3
	proof["item_seq_add_module_order"] = state.source_item_seq_add_module_state([0, 0], 0, [{"item_id": 1, "amount": 1}, {"item_id": 0, "amount": 1}]).get("values") == [1, 1]
	proof["item_seq_add_module_input_untouched"] = values == [1, 2, 3]
	proof["item_seq_add_module_result_keys"] = r.size() == 2 and r.has("values") and r.has("total")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqAddModuleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
