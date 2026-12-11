extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.addPlanet(Planet) (N2705, core/src/mindustry/content/TechTree.java)
	var nodes: Array = [
		{"parent": -1, "children": [1, 2], "content": "core", "objectives": [], "database_tabs": [], "shown_planets": ["serpulo"]},
		{"parent": 0, "children": [], "content": "conveyor", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [], "content": "duo", "objectives": [], "database_tabs": [], "shown_planets": ["serpulo"]},
	]
	var r: Dictionary = state.source_tech_node_add_planet_state(nodes, 0, "serpulo")
	var out: Array = r.get("nodes", [])
	proof["tech_node_add_planet_all_nodes"] = out[1].get("shown_planets") == ["serpulo"] and out[2].get("shown_planets") == ["serpulo", "serpulo"]
	proof["tech_node_add_planet_self"] = out[0].get("shown_planets") == ["serpulo", "serpulo"]
	proof["tech_node_add_planet_visited"] = r.get("visited") == [0, 1, 2]
	var sub: Dictionary = state.source_tech_node_add_planet_state(nodes, 2, "erekir")
	proof["tech_node_add_planet_subtree_only"] = sub.get("nodes", [])[2].get("shown_planets") == ["serpulo", "erekir"] and sub.get("nodes", [])[1].get("shown_planets") == []
	proof["tech_node_add_planet_duplicate_kept"] = out[2].get("shown_planets", []).size() == 2
	proof["tech_node_add_planet_tabs_untouched"] = out[0].get("database_tabs") == []
	proof["tech_node_add_planet_input_untouched"] = nodes[1].get("shown_planets") == []
	proof["tech_node_add_planet_deterministic"] = state.source_tech_node_add_planet_state(nodes, 0, "serpulo").get("visited") == [0, 1, 2]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeAddPlanetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
