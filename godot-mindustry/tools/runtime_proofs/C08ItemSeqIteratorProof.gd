extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.iterator() (N2701, core/src/mindustry/type/ItemSeq.java)
	var values: Array = [3, 0, 5]
	var r: Dictionary = state.source_item_seq_iterator_state(values, ["copper", "graphite", "lead"])
	proof["item_seq_iterator_count"] = r.get("count") == 2
	proof["item_seq_iterator_first"] = r.get("items")[0].get("item") == "copper" and r.get("items")[0].get("amount") == 3
	proof["item_seq_iterator_zero_skipped"] = r.get("items")[1].get("item") == "lead" and r.get("items")[1].get("amount") == 5
	proof["item_seq_iterator_empty"] = state.source_item_seq_iterator_state([0, 0], ["copper", "lead"]).get("count") == 0
	proof["item_seq_iterator_negative_kept"] = state.source_item_seq_iterator_state([-2], ["copper"]).get("items")[0].get("amount") == -2
	proof["item_seq_iterator_result_keys"] = r.size() == 2 and r.has("items")
	proof["item_seq_iterator_input_not_mutated"] = values == [3, 0, 5]
	proof["item_seq_iterator_deterministic"] = state.source_item_seq_iterator_state([3, 0, 5], ["copper", "graphite", "lead"]).get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqIteratorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
