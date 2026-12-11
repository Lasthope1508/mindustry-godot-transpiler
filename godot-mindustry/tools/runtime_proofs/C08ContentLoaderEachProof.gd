extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.each(Cons<Content>) (N2703): core/src/mindustry/core/ContentLoader.java
	var a: Dictionary = {"name": "a", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var b: Dictionary = {"name": "b", "type_ordinal": 0, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var c: Dictionary = {"name": "c", "type_ordinal": 2, "is_mappable": true, "minfo": {"mod": null, "source_file": null}}
	var cmap: Array = [[a, b], [], [c]]
	var visited: Array = state.source_content_loader_each_state(cmap).get("visited")
	proof["each_ordinal_order"] = is_same(visited[2], c)
	proof["each_seq_order"] = is_same(visited[0], a) and is_same(visited[1], b)
	proof["each_empty_seqs_skipped"] = visited.size() == 3
	proof["each_count_total"] = visited.size() == 3
	proof["each_identity_preserved"] = is_same(visited[0], a)
	proof["each_input_not_mutated"] = cmap.size() == 3 and cmap[0].size() == 2
	proof["each_empty_map_empty"] = state.source_content_loader_each_state([[], []]).get("visited").is_empty()
	proof["each_single"] = state.source_content_loader_each_state([[a]]).get("visited").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderEachProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
