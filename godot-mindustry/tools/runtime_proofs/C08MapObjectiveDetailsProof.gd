extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.MapObjective.details() (N2636):
# MapObjectives.MapObjective.details() (core/src/mindustry/game/MapObjectives.java):
# public @Nullable String details(){
# return details;
# Frame: The details field is nullable; the frame hands the precomputed string or null.

	proof['map_objective_details_present'] = map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now").get("details") == "Deploy now"
	proof['map_objective_details_null'] = map_objectives_state.source_map_objectives_map_objective_details_state(null).get("details") == null
	proof['map_objective_details_empty'] = map_objectives_state.source_map_objectives_map_objective_details_state("").get("details") == ""
	proof['map_objective_details_present_is_string'] = typeof(map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now").get("details")) == TYPE_STRING
	proof['map_objective_details_null_is_nil'] = typeof(map_objectives_state.source_map_objectives_map_objective_details_state(null).get("details")) == TYPE_NIL
	proof['map_objective_details_idempotent'] = map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now") == map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now")
	proof['map_objective_details_result_has_key'] = map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now").has("details")
	proof['map_objective_details_result_size_one'] = map_objectives_state.source_map_objectives_map_objective_details_state("Deploy now").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveDetailsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
