extends Node

const map_objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- MapObjectives.FlagObjective.text() (N2638):
# MapObjectives.FlagObjective.text() (core/src/mindustry/game/MapObjectives.java):
# public String text(){
#         if(text == null) return null;
#         if(text.startsWith("@")){ ... } else { return text; }
# Frame: The null / "@"-locale / raw branches resolve before the frame; the frame hands the resolved string (nullable).

	proof['flag_objective_text_value'] = map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position").get("text") == "Hold the position"
	proof['flag_objective_text_null'] = map_objectives_state.source_map_objectives_flag_objective_text_state(null).get("text") == null
	proof['flag_objective_text_is_string'] = typeof(map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position").get("text")) == TYPE_STRING
	proof['flag_objective_text_idempotent'] = map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position") == map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position")
	proof['flag_objective_text_returns_variant'] = typeof(map_objectives_state.source_map_objectives_flag_objective_text_state(null).get("text")) == TYPE_NIL
	proof['flag_objective_text_result_has_key'] = map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position").has("text")
	proof['flag_objective_text_result_size_one'] = map_objectives_state.source_map_objectives_flag_objective_text_state("Hold the position").size() == 1
	proof['flag_objective_text_passthrough'] = map_objectives_state.source_map_objectives_flag_objective_text_state("Other flag text").get("text") == "Other flag text"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FlagObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
