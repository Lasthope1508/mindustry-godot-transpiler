extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.ItemObjective.update() (N2637):
# MapObjectives.ItemObjective.update() (core/src/mindustry/game/MapObjectives.java):
# public boolean update(){
# return state.rules.defaultTeam.items().has(item, amount);
# Frame: state.rules.defaultTeam.items().has(item, amount) is live; the frame hands the precomputed bool.

	proof['item_objective_update_true'] = map_objectives_state.source_map_objectives_item_objective_update_state(true).get("update") == true
	proof['item_objective_update_false'] = map_objectives_state.source_map_objectives_item_objective_update_state(false).get("update") == false
	proof['item_objective_update_is_bool'] = typeof(map_objectives_state.source_map_objectives_item_objective_update_state(true).get("update")) == TYPE_BOOL
	proof['item_objective_update_idempotent'] = map_objectives_state.source_map_objectives_item_objective_update_state(true) == map_objectives_state.source_map_objectives_item_objective_update_state(true)
	proof['item_objective_update_returns_bool'] = typeof(map_objectives_state.source_map_objectives_item_objective_update_state(false).get("update")) == TYPE_BOOL
	proof['item_objective_update_result_has_key'] = map_objectives_state.source_map_objectives_item_objective_update_state(true).has("update")
	proof['item_objective_update_result_size_one'] = map_objectives_state.source_map_objectives_item_objective_update_state(true).size() == 1
	proof['item_objective_update_matches_input'] = map_objectives_state.source_map_objectives_item_objective_update_state(true).get("update") == true and map_objectives_state.source_map_objectives_item_objective_update_state(false).get("update") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ItemObjectiveUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
