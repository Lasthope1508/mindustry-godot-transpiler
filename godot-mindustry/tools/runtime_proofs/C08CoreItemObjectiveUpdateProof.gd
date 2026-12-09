extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.CoreItemObjective.update() (N2637):
# MapObjectives.CoreItemObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return state.stats.coreItemCount.get(item) >= amount;
# Frame: state.stats.coreItemCount.get(item) is live; the frame hands the precomputed count and target amount.

	proof['core_item_objective_update_met'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5).get("update") == true
	proof['core_item_objective_update_above'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(7, 5).get("update") == true
	proof['core_item_objective_update_below'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(4, 5).get("update") == false
	proof['core_item_objective_update_zero_target'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(0, 0).get("update") == true
	proof['core_item_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5).get("update")) == TYPE_BOOL
	proof['core_item_objective_update_idempotent'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5) == map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5)
	proof['core_item_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5).has("update")
	proof['core_item_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_core_item_objective_update_state(5, 5).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CoreItemObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
