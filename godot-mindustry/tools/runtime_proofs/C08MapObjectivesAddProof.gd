extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.add(MapObjective...) (N2706, core/src/mindustry/game/MapObjectives.java)
	var root: Dictionary = {"name": "root", "children": [{"name": "a", "children": [{"name": "a1", "children": []}]}, {"name": "b", "children": []}]}
	var solo: Dictionary = {"name": "solo", "children": []}
	var existing: Array = [{"name": "existing", "children": []}]
	var r: Dictionary = state.source_map_objectives_add_state([root, solo], existing)
	var names: Array = []
	for node in r.get("all"):
		names.append(node.get("name"))
	proof["map_objectives_add_post_order"] = names == ["existing", "a1", "a", "b", "root", "solo"]
	var added_names: Array = []
	for node in r.get("added"):
		added_names.append(node.get("name"))
	proof["map_objectives_add_added_list"] = added_names == ["a1", "a", "b", "root", "solo"]
	var cleared := true
	for node in r.get("added"):
		if node.get("children") != []:
			cleared = false
	proof["map_objectives_add_children_cleared"] = cleared
	proof["map_objectives_add_empty_noop"] = state.source_map_objectives_add_state([], existing).get("all").size() == 1
	proof["map_objectives_add_single_leaf"] = state.source_map_objectives_add_state([solo], []).get("added").size() == 1
	proof["map_objectives_add_existing_first"] = names[0] == "existing"
	proof["map_objectives_add_input_untouched"] = root.get("children").size() == 2 and existing.size() == 1
	proof["map_objectives_add_deterministic"] = state.source_map_objectives_add_state([root, solo], existing).get("added").size() == 5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesAddProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
