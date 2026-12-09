extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# UI.roundAmount(int) (N2641):
# UI.roundAmount(int) (UI.java:801-816):
#     public static int roundAmount(int number){
#         if(number >= 1_000_000_000){
#             return Mathf.round(number, 100_000_000);
#         } ...
# Frame: pure arithmetic; GD ports the guards verbatim. Arc
# Mathf.round(int, int) is TRUNCATING (value / step) * step --
# 150 rounds to 100, 999 to 900, 19 to 10.

	proof['rounded_value'] = ui_state.source_ui_round_amount_state(1500000).get("rounded") == 1500000
	proof['rounded_is_int'] = typeof(ui_state.source_ui_round_amount_state(1500000).get("rounded")) == TYPE_INT
	proof['rounded_idempotent'] = ui_state.source_ui_round_amount_state(1500000) == ui_state.source_ui_round_amount_state(1500000)
	proof['rounded_result_has_key'] = ui_state.source_ui_round_amount_state(1500000).has("rounded")
	proof['rounded_result_size_one'] = ui_state.source_ui_round_amount_state(1500000).size() == 1
	proof['rounded_billions'] = ui_state.source_ui_round_amount_state(1234567890).get("rounded") == 1200000000
	proof['rounded_hundreds'] = ui_state.source_ui_round_amount_state(150).get("rounded") == 100 and ui_state.source_ui_round_amount_state(999).get("rounded") == 900
	proof['rounded_tens'] = ui_state.source_ui_round_amount_state(19).get("rounded") == 10 and ui_state.source_ui_round_amount_state(5).get("rounded") == 5

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIRoundAmountProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
