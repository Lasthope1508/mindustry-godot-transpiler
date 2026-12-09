extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# UI.formatTime(float) (N2641):
# UI.formatTime(float) (UI.java:767-775):
#     public static String formatTime(float ticks){
#         int seconds = (int)(ticks / 60);
#         if(seconds < 60) return "0:" + (seconds < 10 ? "0" : "") + seconds;
#         ...
#         return hours + ":" + ... + ":" + ...;
# Frame: pure arithmetic on ticks; GD ports the three branches
# verbatim. 219660 ticks = 3661 seconds = 1:01:01.

	proof['formatted_value'] = ui_state.source_ui_format_time_state(219660.0).get("formatted") == "1:01:01"
	proof['formatted_is_string'] = typeof(ui_state.source_ui_format_time_state(219660.0).get("formatted")) == TYPE_STRING
	proof['formatted_idempotent'] = ui_state.source_ui_format_time_state(219660.0) == ui_state.source_ui_format_time_state(219660.0)
	proof['formatted_result_has_key'] = ui_state.source_ui_format_time_state(219660.0).has("formatted")
	proof['formatted_result_size_one'] = ui_state.source_ui_format_time_state(219660.0).size() == 1
	proof['formatted_under_minute'] = ui_state.source_ui_format_time_state(90.0).get("formatted") == "0:01"
	proof['formatted_minutes'] = ui_state.source_ui_format_time_state(6000.0).get("formatted") == "1:40"
	proof['formatted_negative'] = ui_state.source_ui_format_time_state(-90.0).get("formatted") == "0:0-1"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIFormatTimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
