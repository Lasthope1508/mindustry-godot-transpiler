extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.node(UnlockableContent, Seq<Objective>, Runnable) (N2701, core/src/mindustry/content/TechTree.java)
	var r: Dictionary = state.source_tech_tree_node_objectives_state("duo", ["sector-complete"], "children-token", ["copper"])
	proof["tech_tree_node_objectives_content"] = r.get("content") == "duo"
	proof["tech_tree_node_objectives_requirements"] = r.get("requirements") == ["copper"]
	proof["tech_tree_node_objectives_verbatim"] = r.get("objectives") == ["sector-complete"]
	proof["tech_tree_node_objectives_children"] = r.get("children") == "children-token"
	proof["tech_tree_node_objectives_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_objectives_empty"] = state.source_tech_tree_node_objectives_state("duo", [], "c", []).get("objectives") == []
	proof["tech_tree_node_objectives_result_keys"] = r.size() == 5 and r.has("objectives")
	proof["tech_tree_node_objectives_deterministic"] = state.source_tech_tree_node_objectives_state("duo", ["sector-complete"], "children-token", ["copper"]).get("requirements") == ["copper"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeObjectivesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
