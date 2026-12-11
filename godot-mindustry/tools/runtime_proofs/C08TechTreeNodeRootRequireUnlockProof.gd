extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.nodeRoot(String, UnlockableContent, boolean, Runnable) (N2705, core/src/mindustry/content/TechTree.java)
	var roots_in: Array = [{"name": "erekir", "content": "core-bastion"}]
	var r: Dictionary = state.source_tech_tree_node_root_require_unlock_state("serpulo", "core-shard", true, "children-token", ["copper"], roots_in)
	proof["tech_tree_node_root_require_unlock_true"] = r.get("require_unlock") == true
	proof["tech_tree_node_root_require_unlock_name"] = r.get("name") == "serpulo"
	proof["tech_tree_node_root_require_unlock_content"] = r.get("content") == "core-shard"
	proof["tech_tree_node_root_require_unlock_requirements"] = r.get("requirements") == ["copper"]
	proof["tech_tree_node_root_require_unlock_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_root_require_unlock_roots_appended"] = r.get("roots", []).size() == 2 and r.get("roots", [])[1].get("name") == "serpulo" and r.get("roots", [])[1].get("require_unlock") == true
	proof["tech_tree_node_root_require_unlock_roots_input_untouched"] = roots_in.size() == 1
	proof["tech_tree_node_root_require_unlock_deterministic"] = state.source_tech_tree_node_root_require_unlock_state("serpulo", "core-shard", false, "children-token", ["copper"], []).get("require_unlock") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeRootRequireUnlockProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
