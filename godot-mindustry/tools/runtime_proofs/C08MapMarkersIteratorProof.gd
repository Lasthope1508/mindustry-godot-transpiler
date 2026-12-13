extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"token": "a", "array_index": 0}
	var b: Dictionary = {"token": "b", "array_index": 1}
	var c: Dictionary = {"token": "c", "array_index": 2}
	var all: Array = [a, b, c]
	var r: Dictionary = state.source_map_markers_iterator_state(all)
	proof["iterator_order"] = r.get("markers")[0].get("token") == "a" and r.get("markers")[1].get("token") == "b" and r.get("markers")[2].get("token") == "c"
	proof["iterator_count"] = r.get("count") == 3
	var empty: Dictionary = state.source_map_markers_iterator_state([])
	proof["iterator_empty"] = empty.get("markers") == [] and empty.get("count") == 0
	var single: Dictionary = state.source_map_markers_iterator_state([a])
	proof["iterator_single"] = single.get("count") == 1 and is_same(single.get("markers")[0], a)
	proof["iterator_element_identity"] = is_same(r.get("markers")[1], b)
	proof["iterator_copy_not_same"] = not is_same(r.get("markers"), all)
	proof["iterator_input_not_mutated"] = all.size() == 3 and a.get("array_index") == 0
	var swapped: Dictionary = state.source_map_markers_iterator_state([c, b])
	proof["iterator_after_remove_order"] = swapped.get("markers")[0].get("token") == "c" and swapped.get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersIteratorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
