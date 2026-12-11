extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.addDatabaseTab(UnlockableContent) (N2705, core/src/mindustry/content/TechTree.java)
	var nodes: Array = [
		{"parent": -1, "children": [1, 2], "content": "core", "objectives": [], "database_tabs": ["core"], "shown_planets": []},
		{"parent": 0, "children": [], "content": "conveyor", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [], "content": "duo", "objectives": [], "database_tabs": ["core"], "shown_planets": []},
	]
	var r: Dictionary = state.source_tech_node_add_database_tab_state(nodes, 0, "core")
	var out: Array = r.get("nodes", [])
	proof["tech_node_add_database_tab_all_nodes"] = out[1].get("database_tabs") == ["core"] and out[2].get("database_tabs") == ["core", "core"]
	proof["tech_node_add_database_tab_self"] = out[0].get("database_tabs") == ["core", "core"]
	proof["tech_node_add_database_tab_visited"] = r.get("visited") == [0, 1, 2]
	var sub: Dictionary = state.source_tech_node_add_database_tab_state(nodes, 1, "items")
	proof["tech_node_add_database_tab_subtree_only"] = sub.get("nodes", [])[1].get("database_tabs") == ["items"] and sub.get("nodes", [])[0].get("database_tabs") == ["core"]
	proof["tech_node_add_database_tab_duplicate_kept"] = out[2].get("database_tabs", []).size() == 2
	proof["tech_node_add_database_tab_existing_kept"] = out[0].get("database_tabs", [])[0] == "core"
	proof["tech_node_add_database_tab_input_untouched"] = nodes[1].get("database_tabs") == []
	proof["tech_node_add_database_tab_deterministic"] = state.source_tech_node_add_database_tab_state(nodes, 0, "core").get("visited") == [0, 1, 2]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeAddDatabaseTabProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
