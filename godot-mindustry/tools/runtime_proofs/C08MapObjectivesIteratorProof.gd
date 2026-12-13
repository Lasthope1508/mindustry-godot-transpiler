extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"name": "a"}
	var b: Dictionary = {"name": "b"}
	var c: Dictionary = {"name": "c"}
	var all: Array = [a, b, c]
	var r: Dictionary = state.source_map_objectives_iterator_state(all)
	proof["iterator_order"] = r.get("objectives")[0].get("name") == "a" and r.get("objectives")[1].get("name") == "b" and r.get("objectives")[2].get("name") == "c"
	proof["iterator_count"] = r.get("count") == 3
	var e: Dictionary = state.source_map_objectives_iterator_state([])
	proof["iterator_empty"] = e.get("objectives") == [] and e.get("count") == 0
	var one: Dictionary = state.source_map_objectives_iterator_state([a])
	proof["iterator_single"] = one.get("count") == 1 and is_same(one.get("objectives")[0], a)
	proof["iterator_element_identity"] = is_same(r.get("objectives")[1], b)
	proof["iterator_copy_not_same"] = not is_same(r.get("objectives"), all)
	proof["iterator_input_not_mutated"] = all.size() == 3 and a.get("name") == "a"
	var swapped: Dictionary = state.source_map_objectives_iterator_state([c, b])
	proof["iterator_after_remove_order"] = swapped.get("objectives")[0].get("name") == "c" and swapped.get("count") == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesIteratorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
