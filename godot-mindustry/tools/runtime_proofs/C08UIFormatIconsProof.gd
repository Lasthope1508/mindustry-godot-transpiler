extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# UI.formatIcons(String) (N2641):
# UI.formatIcons(String) (UI.java:736-760):
#     public static String formatIcons(String s){
#         if(!s.contains(":")) return s;
#         ...
#         return changed ? buffer.toString() : s;
# Frame: Iconc.codes and the Fonts unicode fallback travel as
# precomputed dictionaries; GD ports the tokenizer loop verbatim.
# Java String.split(":") drops trailing empty strings -- GD trims
# them before the loop. ":copper: x:copper:" pins the trim (the
# trailing ":" would otherwise append an empty literal token).

	proof['formatted_value'] = ui_state.source_ui_format_icons_state(":copper: x:copper:", {"copper": 65}, {}).get("formatted") == "A xA"
	proof['formatted_is_string'] = typeof(ui_state.source_ui_format_icons_state(":copper:", {"copper": 65}, {}).get("formatted")) == TYPE_STRING
	proof['formatted_idempotent'] = ui_state.source_ui_format_icons_state(":copper: x", {"copper": 65}, {}) == ui_state.source_ui_format_icons_state(":copper: x", {"copper": 65}, {})
	proof['formatted_result_has_key'] = ui_state.source_ui_format_icons_state(":copper:", {"copper": 65}, {}).has("formatted")
	proof['formatted_result_size_one'] = ui_state.source_ui_format_icons_state(":copper:", {"copper": 65}, {}).size() == 1
	proof['formatted_no_colon_passthrough'] = ui_state.source_ui_format_icons_state("plain text", {}, {}).get("formatted") == "plain text"
	proof['formatted_unknown_passthrough'] = ui_state.source_ui_format_icons_state(":nope: x", {}, {}).get("formatted") == ":nope: x"
	proof['formatted_unicode_fallback'] = ui_state.source_ui_format_icons_state(":heart:!", {}, {"heart": "♥"}).get("formatted") == "♥!"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIFormatIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
