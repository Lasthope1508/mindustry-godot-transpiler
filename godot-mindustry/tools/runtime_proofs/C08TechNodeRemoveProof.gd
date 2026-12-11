extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.remove() (N2705, core/src/mindustry/content/TechTree.java)
	var nodes: Array = [
		{"parent": -1, "children": [1, 2], "content": "core", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [3], "content": "conveyor", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 0, "children": [], "content": "duo", "objectives": [], "database_tabs": [], "shown_planets": []},
		{"parent": 1, "children": [], "content": "router", "objectives": [], "database_tabs": [], "shown_planets": []},
	]
	var r: Dictionary = state.source_tech_node_remove_state(nodes, [0, 1, 2, 3], 1)
	proof["tech_node_remove_from_all"] = r.get("all") == [0, 2, 3] and r.get("removed_from_all") == true
	proof["tech_node_remove_from_parent"] = r.get("nodes", [])[0].get("children") == [2] and r.get("removed_from_parent") == true
	proof["tech_node_remove_sibling_kept"] = r.get("nodes", [])[0].get("children", []).has(2)
	var root_r: Dictionary = state.source_tech_node_remove_state(nodes, [0, 1, 2, 3], 0)
	proof["tech_node_remove_root_no_parent"] = root_r.get("all") == [1, 2, 3] and root_r.get("removed_from_parent") == false
	proof["tech_node_remove_own_children_kept"] = r.get("nodes", [])[1].get("children") == [3] and r.get("nodes", [])[1].get("parent") == 0
	var absent: Dictionary = state.source_tech_node_remove_state(nodes, [0, 2, 3], 1)
	proof["tech_node_remove_absent_from_all"] = absent.get("removed_from_all") == false and absent.get("all") == [0, 2, 3]
	proof["tech_node_remove_input_untouched"] = nodes[0].get("children") == [1, 2]
	proof["tech_node_remove_deterministic"] = state.source_tech_node_remove_state(nodes, [0, 1, 2, 3], 1).get("all") == [0, 2, 3]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
