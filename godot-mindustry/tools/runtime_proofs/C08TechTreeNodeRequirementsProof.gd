extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.node(UnlockableContent, ItemStack[], Runnable) (N2701, core/src/mindustry/content/TechTree.java)
	var r: Dictionary = state.source_tech_tree_node_requirements_state("duo", [{"item": "copper", "amount": 35}], "children-token")
	proof["tech_tree_node_requirements_content"] = r.get("content") == "duo"
	proof["tech_tree_node_requirements_verbatim"] = r.get("requirements") == [{"item": "copper", "amount": 35}]
	proof["tech_tree_node_requirements_objectives_null"] = r.get("objectives") == null
	proof["tech_tree_node_requirements_children"] = r.get("children") == "children-token"
	proof["tech_tree_node_requirements_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_requirements_empty"] = state.source_tech_tree_node_requirements_state("duo", [], "c").get("requirements") == []
	proof["tech_tree_node_requirements_result_keys"] = r.size() == 5 and r.has("requirements")
	proof["tech_tree_node_requirements_deterministic"] = state.source_tech_tree_node_requirements_state("duo", [], "children-token").get("objectives") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
