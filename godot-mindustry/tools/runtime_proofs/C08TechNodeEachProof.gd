extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.each(Cons<TechNode>) (N2705, core/src/mindustry/content/TechTree.java)
	var nodes: Array = [
		{"parent": -1, "children": [1, 2], "content": "core", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [3], "content": "conveyor", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [], "content": "duo", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 1, "children": [], "content": "router", "objectives": [], "database_tabs": [], "shown_planets": []},
	]
	var r: Dictionary = state.source_tech_node_each_state(nodes, 0)
	proof["tech_node_each_preorder"] = r.get("visited") == [0, 1, 3, 2]
	proof["tech_node_each_includes_self"] = r.get("visited", [])[0] == 0
	proof["tech_node_each_contents"] = r.get("visited_contents") == ["core", "conveyor", "router", "duo"]
	proof["tech_node_each_leaf"] = state.source_tech_node_each_state(nodes, 2).get("visited") == [2]
	proof["tech_node_each_subtree"] = state.source_tech_node_each_state(nodes, 1).get("visited") == [1, 3]
	proof["tech_node_each_size"] = r.get("visited", []).size() == 4
	proof["tech_node_each_input_untouched"] = nodes[0].get("children") == [1, 2]
	proof["tech_node_each_deterministic"] = state.source_tech_node_each_state(nodes, 0).get("visited") == [0, 1, 3, 2]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeEachProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
