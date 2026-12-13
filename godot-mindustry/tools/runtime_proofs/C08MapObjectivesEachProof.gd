extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var all: Array = [{"name": "a", "qualified": true}, {"name": "b", "qualified": false}, {"name": "c", "qualified": true}]
	var r: Dictionary = state.source_map_objectives_each_state(all)
	proof["each_visits_unqualified"] = r.get("visited") == ["a", "b", "c"]
	proof["each_order"] = r.get("visited")[0] == "a" and r.get("visited")[2] == "c"
	proof["each_count"] = r.get("visited_count") == 3
	var e: Dictionary = state.source_map_objectives_each_state([])
	proof["each_empty"] = e.get("visited") == [] and e.get("visited_count") == 0
	var one: Dictionary = state.source_map_objectives_each_state([{"name": "x", "qualified": false}])
	proof["each_single"] = one.get("visited") == ["x"] and one.get("visited_count") == 1
	var dup: Dictionary = state.source_map_objectives_each_state([{"name": "a", "qualified": true}, {"name": "a", "qualified": true}])
	proof["each_duplicates_twice"] = dup.get("visited") == ["a", "a"] and dup.get("visited_count") == 2
	proof["each_input_not_mutated"] = all.size() == 3 and all[1].get("qualified") == false
	proof["each_names_only"] = typeof(r.get("visited")[0]) == TYPE_STRING

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesEachProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
