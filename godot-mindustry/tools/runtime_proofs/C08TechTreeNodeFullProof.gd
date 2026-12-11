extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.node(UnlockableContent, ItemStack[], Seq<Objective>, Runnable) (N2705, core/src/mindustry/content/TechTree.java)
	var sector_ctx: Dictionary = {"present": true, "content": "ground-zero", "is_sector_preset": true}
	var r: Dictionary = state.source_tech_tree_node_full_state("duo", ["copper"], [{"type": "Research", "content": "conveyor"}], "children-token", [{"type": "Research", "content": "core-shard"}], sector_ctx)
	proof["tech_tree_node_full_sector_inserted_first"] = r.get("sector_complete_inserted") == true and r.get("objectives", [])[0].get("type") == "SectorComplete" and r.get("objectives", [])[0].get("preset") == "ground-zero"
	proof["tech_tree_node_full_objectives_order"] = r.get("objectives", []).size() == 3 and r.get("objectives", [])[1].get("content") == "core-shard" and r.get("objectives", [])[2].get("content") == "conveyor"
	var dup: Dictionary = state.source_tech_tree_node_full_state("duo", [], [{"type": "SectorComplete", "preset": "ground-zero"}], "children-token", [], sector_ctx)
	proof["tech_tree_node_full_no_duplicate_sector"] = dup.get("sector_complete_inserted") == false and dup.get("objectives", []).size() == 1
	var null_obj: Dictionary = state.source_tech_tree_node_full_state("duo", [], null, "children-token", [{"type": "Research", "content": "core-shard"}], sector_ctx)
	proof["tech_tree_node_full_null_objectives"] = null_obj.get("objectives", []).size() == 2 and null_obj.get("objectives", [])[0].get("type") == "SectorComplete"
	var plain_ctx: Dictionary = {"present": true, "content": "core-shard", "is_sector_preset": false}
	proof["tech_tree_node_full_non_sector_context"] = state.source_tech_tree_node_full_state("duo", [], [], "children-token", [], plain_ctx).get("sector_complete_inserted") == false
	proof["tech_tree_node_full_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_full_context_restored"] = r.get("context_restored") == true
	proof["tech_tree_node_full_deterministic"] = state.source_tech_tree_node_full_state("duo", [], null, "children-token", [], {"present": false, "content": null, "is_sector_preset": false}).get("objectives", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
