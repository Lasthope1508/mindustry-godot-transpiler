extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.MapObjective.text() (N2636):
# MapObjectives.MapObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public @Nullable String text(){
# return null;
# Frame: The base text() is a constant null; subclasses override it (their text() is not in this slot).

	proof['map_objective_text_null'] = map_objectives_state.source_map_objectives_map_objective_text_state().get("text") == null
	proof['map_objective_text_is_nil'] = typeof(map_objectives_state.source_map_objectives_map_objective_text_state().get("text")) == TYPE_NIL
	proof['map_objective_text_idempotent'] = map_objectives_state.source_map_objectives_map_objective_text_state() == map_objectives_state.source_map_objectives_map_objective_text_state()
	proof['map_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_map_objective_text_state().has("text")
	proof['map_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_map_objective_text_state().size() == 1
	proof['map_objective_text_has_exactly_text_key'] = map_objectives_state.source_map_objectives_map_objective_text_state().keys() == ["text"]
	proof['map_objective_text_echo_null'] = map_objectives_state.source_map_objectives_map_objective_text_state().get("text") == null
	proof['map_objective_text_not_string'] = typeof(map_objectives_state.source_map_objectives_map_objective_text_state().get("text")) != TYPE_STRING

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
