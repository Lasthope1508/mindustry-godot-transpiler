extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.nodeProduce(UnlockableContent, Runnable) (N2701, core/src/mindustry/content/TechTree.java)
	var r: Dictionary = state.source_tech_tree_node_produce_state("copper", "children-token", ["lead"])
	proof["tech_tree_node_produce_content"] = r.get("content") == "copper"
	proof["tech_tree_node_produce_objectives_empty"] = r.get("objectives") == []
	proof["tech_tree_node_produce_requirements"] = r.get("requirements") == ["lead"]
	proof["tech_tree_node_produce_children"] = r.get("children") == "children-token"
	proof["tech_tree_node_produce_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_produce_empty_requirements"] = state.source_tech_tree_node_produce_state("copper", "c", []).get("requirements") == []
	proof["tech_tree_node_produce_result_keys"] = r.size() == 5 and r.has("objectives")
	proof["tech_tree_node_produce_deterministic"] = state.source_tech_tree_node_produce_state("copper", "children-token", ["lead"]).get("objectives") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeProduceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
