extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cmap: Array = []
	for i in range(18):
		cmap.append([])
	cmap[0] = ["copper", "lead", "metaglass"]
	cmap[1] = ["block-a"]
	var r: Dictionary = state.source_content_loader_items_state(cmap)
	var contents: Array = r.get("contents")
	proof["it_returns_item_seq"] = contents == ["copper", "lead", "metaglass"]
	proof["it_id_order"] = contents[0] == "copper" and contents[2] == "metaglass"
	proof["it_alias_same_array"] = is_same(contents, cmap[0])
	proof["it_not_block_seq"] = not contents.has("block-a")
	var empty_map: Array = [[], ["block-a"]]
	proof["it_empty_when_no_items"] = state.source_content_loader_items_state(empty_map).get("contents") == []
	contents.append("graphite")
	proof["it_mutation_visible"] = cmap[0].size() == 4 and cmap[0][3] == "graphite"
	proof["it_other_types_untouched"] = cmap[1] == ["block-a"] and cmap.size() == 18
	proof["it_size_matches"] = contents.size() == 4
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderItemsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
