extends Node

const objectives_state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# MapObjectives.TimerObjective.text() (N2647):
# MapObjectives.TimerObjective.text() (MapObjectives.java:542-580):
#     public String text(){
#         if(text != null){
#             int i = (int)((duration * state.rules.objectiveTimerMultiplier - countup) / 60f);
#             ...
#             if(text.startsWith("@")){
#                 if(state.mapLocales.containsProperty(text.substring(1))){
#                     return state.mapLocales.getFormatted(text.substring(1), timeString.toString());
#                 }
#                 return Core.bundle.format(text.substring(1), timeString.toString());
#             }else{
#                 return Core.bundle.formatString(text, timeString.toString());
#             }
#         }
#         return null;
#     }
# Frame: duration / multiplier / countup arrive
# precomputed; GD builds the m:ss time string itself.
# The three formatted results arrive precomputed for
# the same time string; GD only picks the branch. The
# catch-mutation `text = ""` is NOT modeled -- proof
# only uses valid format strings.

	proof['text_value'] = objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 120.0, 1.0, 0.0, false, false, "", "", "Hold 2").get("text") == "Hold 2"
	proof['text_locale'] = objectives_state.source_map_objectives_timer_objective_text_state("@timer", 120.0, 1.0, 0.0, true, true, "Time left: 2", "Timer: 2", "").get("text") == "Time left: 2"
	proof['text_bundle'] = objectives_state.source_map_objectives_timer_objective_text_state("@timer", 120.0, 1.0, 0.0, true, false, "", "Timer: 2", "").get("text") == "Timer: 2"
	proof['text_minutes'] = objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 3600.0, 1.0, 0.0, false, false, "", "", "Hold 1:00").get("text") == "Hold 1:00"
	proof['text_null'] = objectives_state.source_map_objectives_timer_objective_text_state(null, 120.0, 1.0, 0.0, false, false, "", "", "").get("text") == null
	proof['text_is_string'] = typeof(objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 120.0, 1.0, 0.0, false, false, "", "", "Hold 2").get("text")) == TYPE_STRING
	proof['text_idempotent'] = objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 120.0, 1.0, 0.0, false, false, "", "", "Hold 2") == objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 120.0, 1.0, 0.0, false, false, "", "", "Hold 2")
	proof['text_result_has_key'] = objectives_state.source_map_objectives_timer_objective_text_state("Hold {0}", 120.0, 1.0, 0.0, false, false, "", "", "Hold 2").has("text")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TimerObjectiveTextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
