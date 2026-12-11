extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.nodeRoot(String, UnlockableContent, Runnable) (N2701, core/src/mindustry/content/TechTree.java)
	var r: Dictionary = state.source_tech_tree_node_root_state("serpulo", "core-shard", "children-token", ["copper"])
	proof["tech_tree_node_root_require_unlock_false"] = r.get("require_unlock") == false
	proof["tech_tree_node_root_name"] = r.get("name") == "serpulo"
	proof["tech_tree_node_root_content"] = r.get("content") == "core-shard"
	proof["tech_tree_node_root_requirements"] = r.get("requirements") == ["copper"]
	proof["tech_tree_node_root_children"] = r.get("children") == "children-token"
	proof["tech_tree_node_root_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_root_result_keys"] = r.size() == 6 and r.has("require_unlock")
	proof["tech_tree_node_root_deterministic"] = state.source_tech_tree_node_root_state("serpulo", "core-shard", "children-token", ["copper"]).get("require_unlock") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeRootProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
