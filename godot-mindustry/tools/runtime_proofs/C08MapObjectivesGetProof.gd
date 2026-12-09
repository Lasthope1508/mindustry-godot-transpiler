extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.get(int) (N2634):
# MapObjectives.get(int) (core/src/mindustry/game/MapObjectives.java):
# public @Nullable MapObjective get(int index){
# return index < 0 || index >= all.size ? null : all.get(index);
# Frame: Bounds check is done for real in GD; the frame hands the objective value.

	proof['map_objectives_get_in_range'] = map_objectives_state.source_map_objectives_get_state(1, 3, {"id": 1}).get("objective").get("id") == 1
	proof['map_objectives_get_first'] = map_objectives_state.source_map_objectives_get_state(0, 3, {"id": 0}).get("objective").get("id") == 0
	proof['map_objectives_get_negative_index'] = map_objectives_state.source_map_objectives_get_state(-1, 3, {"id": 9}).get("objective") == null
	proof['map_objectives_get_out_of_range'] = map_objectives_state.source_map_objectives_get_state(3, 3, {"id": 9}).get("objective") == null
	proof['map_objectives_get_is_variant'] = typeof(map_objectives_state.source_map_objectives_get_state(0, 3, {"id": 0}).get("objective")) == TYPE_DICTIONARY
	proof['map_objectives_get_idempotent'] = map_objectives_state.source_map_objectives_get_state(1, 3, {"id": 1}) == map_objectives_state.source_map_objectives_get_state(1, 3, {"id": 1})
	proof['map_objectives_get_result_has_key'] = map_objectives_state.source_map_objectives_get_state(1, 3, {"id": 1}).has("objective")
	proof['map_objectives_get_result_size_one'] = map_objectives_state.source_map_objectives_get_state(1, 3, {"id": 1}).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesGetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
