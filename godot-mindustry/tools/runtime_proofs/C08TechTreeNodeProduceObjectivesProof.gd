extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.nodeProduce(UnlockableContent, Seq<Objective>, Runnable) (N2701, core/src/mindustry/content/TechTree.java)
	var objectives: Array = ["sector-complete"]
	var r: Dictionary = state.source_tech_tree_node_produce_objectives_state("copper", objectives, "children-token", ["lead"])
	proof["tech_tree_node_produce_objectives_appended"] = r.get("objectives").size() == 2 and r.get("objectives")[1].get("type") == "Produce" and r.get("objectives")[1].get("content") == "copper"
	proof["tech_tree_node_produce_objectives_first_kept"] = r.get("objectives")[0] == "sector-complete"
	proof["tech_tree_node_produce_objectives_requirements"] = r.get("requirements") == ["lead"]
	proof["tech_tree_node_produce_objectives_input_not_mutated"] = objectives.size() == 1
	proof["tech_tree_node_produce_objectives_children_run"] = r.get("children_run") == true
	proof["tech_tree_node_produce_objectives_empty_start"] = state.source_tech_tree_node_produce_objectives_state("copper", [], "c", []).get("objectives").size() == 1
	proof["tech_tree_node_produce_objectives_result_keys"] = r.size() == 5 and r.has("objectives")
	proof["tech_tree_node_produce_objectives_deterministic"] = state.source_tech_tree_node_produce_objectives_state("copper", [], "children-token", []).get("objectives")[0].get("type") == "Produce"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechTreeNodeProduceObjectivesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
