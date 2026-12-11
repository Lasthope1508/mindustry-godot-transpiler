extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapObjectives.flatten(MapObjective) (N2706, core/src/mindustry/game/MapObjectives.java)
	var root: Dictionary = {"name": "root", "children": [{"name": "a", "children": [{"name": "a1", "children": []}, {"name": "a2", "children": []}]}, {"name": "b", "children": []}]}
	var r: Dictionary = state.source_map_objectives_flatten_state([], root)
	var names: Array = []
	for node in r.get("all"):
		names.append(node.get("name"))
	proof["map_objectives_flatten_post_order"] = names == ["a1", "a2", "a", "b", "root"]
	proof["map_objectives_flatten_children_cleared"] = r.get("objective").get("children") == []
	proof["map_objectives_flatten_added_list"] = r.get("added").size() == 5
	var appended: Dictionary = state.source_map_objectives_flatten_state([{"name": "existing", "children": []}], {"name": "leaf", "children": []})
	proof["map_objectives_flatten_appends_existing"] = appended.get("all").size() == 2 and appended.get("all")[0].get("name") == "existing"
	proof["map_objectives_flatten_leaf"] = state.source_map_objectives_flatten_state([], {"name": "leaf", "children": []}).get("all").size() == 1
	var deep: Dictionary = {"name": "x", "children": [{"name": "y", "children": [{"name": "z", "children": []}]}]}
	var deep_names: Array = []
	for node in state.source_map_objectives_flatten_state([], deep).get("all"):
		deep_names.append(node.get("name"))
	proof["map_objectives_flatten_deep_chain"] = deep_names == ["z", "y", "x"]
	proof["map_objectives_flatten_input_untouched"] = root.get("children").size() == 2
	proof["map_objectives_flatten_deterministic"] = state.source_map_objectives_flatten_state([], root).get("all").size() == 5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesFlattenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
