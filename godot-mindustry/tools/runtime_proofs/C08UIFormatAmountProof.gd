extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var min_long: int = -9223372036854775807 - 1
	var proof: Dictionary = {}

# UI.formatAmount(long) (N2641):
# UI.formatAmount(long) (UI.java:781-796):
#     public static String formatAmount(long number){
#         if(number == Long.MAX_VALUE) return "∞";
#         if(number == Long.MIN_VALUE) return "-∞";
#         ...
# Frame: Strings.fixed is precomputed per magnitude (fixed_text);
# the bundle suffixes travel as precomputed strings. min_long is
# Long.MIN_VALUE, built as -9223372036854775807 - 1 to avoid a
# GDScript literal overflow.

	proof['formatted_value'] = ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K").get("formatted") == "1.5[gray]B[]"
	proof['formatted_is_string'] = typeof(ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K").get("formatted")) == TYPE_STRING
	proof['formatted_idempotent'] = ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K") == ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K")
	proof['formatted_result_has_key'] = ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K").has("formatted")
	proof['formatted_result_size_one'] = ui_state.source_ui_format_amount_state(1500000000, "1.5", "B", "M", "K").size() == 1
	proof['formatted_infinity'] = ui_state.source_ui_format_amount_state(9223372036854775807, "x", "B", "M", "K").get("formatted") == "∞" and ui_state.source_ui_format_amount_state(min_long, "x", "B", "M", "K").get("formatted") == "-∞"
	proof['formatted_millions'] = ui_state.source_ui_format_amount_state(2500000, "2.5", "B", "M", "K").get("formatted") == "2.5[gray]M[]" and ui_state.source_ui_format_amount_state(1500, "1.5", "B", "M", "K").get("formatted") == "1.5[gray]K[]"
	proof['formatted_small'] = ui_state.source_ui_format_amount_state(15000, "x", "B", "M", "K").get("formatted") == "15[gray]K[]" and ui_state.source_ui_format_amount_state(42, "x", "B", "M", "K").get("formatted") == "42" and ui_state.source_ui_format_amount_state(-1500000000, "1.5", "B", "M", "K").get("formatted") == "-1.5[gray]B[]"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIFormatAmountProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
