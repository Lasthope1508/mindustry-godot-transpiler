extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.eachRunning(Cons<MapObjective>) (N2706, core/src/mindustry/game/MapObjectives.java)
	var all: Array = [{"name": "a", "qualified": true}, {"name": "b", "qualified": false}, {"name": "c", "qualified": true}]
	var r: Dictionary = state.source_map_objectives_each_running_state(all)
	proof["each_running_qualified_only"] = r.get("visited") == ["a", "c"]
	proof["each_running_count"] = r.get("visited_count") == 2
	proof["each_running_none_qualified"] = state.source_map_objectives_each_running_state([{"name": "a", "qualified": false}]).get("visited") == []
	proof["each_running_all_qualified"] = state.source_map_objectives_each_running_state([{"name": "a", "qualified": true}, {"name": "b", "qualified": true}]).get("visited_count") == 2
	proof["each_running_empty"] = state.source_map_objectives_each_running_state([]).get("visited_count") == 0
	proof["each_running_order_preserved"] = r.get("visited")[0] == "a" and r.get("visited")[1] == "c"
	proof["each_running_input_untouched"] = all.size() == 3
	proof["each_running_deterministic"] = state.source_map_objectives_each_running_state(all).get("visited") == ["a", "c"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesEachRunningProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
