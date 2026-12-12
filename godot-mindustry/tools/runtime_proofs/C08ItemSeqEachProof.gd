extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ItemSeq.each(ItemConsumer) (N2724, core/src/mindustry/type/ItemSeq.java)
	var values: Array = [0, 5, 0, -3, 7]
	var names: Array = ["copper", "lead", "coal", "sand", "titanium"]
	var r: Dictionary = state.source_item_seq_each_state(values, names)
	var visited: Array = r.get("visited", [])
	proof["item_seq_each_skips_zero"] = visited.size() == 3
	proof["item_seq_each_index_order"] = visited[0].get("item_id") == 1 and visited[1].get("item_id") == 3 and visited[2].get("item_id") == 4
	proof["item_seq_each_negative_visited"] = visited[1].get("amount") == -3
	proof["item_seq_each_empty"] = state.source_item_seq_each_state([], []).get("visited", [1]).is_empty()
	proof["item_seq_each_all_zero"] = state.source_item_seq_each_state([0, 0], ["a", "b"]).get("visited", [1]).is_empty()
	proof["item_seq_each_amounts"] = visited[0].get("amount") == 5 and visited[2].get("amount") == 7
	proof["item_seq_each_names"] = visited[0].get("item") == "lead" and visited[2].get("item") == "titanium"
	proof["item_seq_each_input_untouched"] = values == [0, 5, 0, -3, 7]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemSeqEachProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
