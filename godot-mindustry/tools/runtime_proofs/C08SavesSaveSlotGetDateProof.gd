extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getDate() (N2632):
# Saves.SaveSlot.getDate() (core/src/mindustry/game/Saves.java):
#     public String getDate(){
#         return dateFormat.format(new Date(meta.timestamp));
# GD does NOT re-format: dateFormat is SimpleDateFormat.getDateTimeInstance() (locale-dependent, no exact GD equivalent) -- the frame hands the formatted string.

	proof["saves_save_slot_get_date_basic"] = saves_state.source_saves_save_slot_get_date_state("Dec 8, 2026, 11:00:00 PM").get("date") == "Dec 8, 2026, 11:00:00 PM"
	proof["saves_save_slot_get_date_other"] = saves_state.source_saves_save_slot_get_date_state("Jan 1, 2020, 12:00:00 AM").get("date") == "Jan 1, 2020, 12:00:00 AM"
	proof["saves_save_slot_get_date_empty"] = saves_state.source_saves_save_slot_get_date_state("").get("date") == ""
	proof["saves_save_slot_get_date_is_string"] = typeof(saves_state.source_saves_save_slot_get_date_state("x").get("date")) == TYPE_STRING
	proof["saves_save_slot_get_date_idempotent"] = saves_state.source_saves_save_slot_get_date_state("x") == saves_state.source_saves_save_slot_get_date_state("x")
	proof["saves_save_slot_get_date_returns_string"] = typeof(saves_state.source_saves_save_slot_get_date_state("x").get("date")) == TYPE_STRING
	proof["saves_save_slot_get_date_result_has_key"] = saves_state.source_saves_save_slot_get_date_state("x").has("date")
	proof["saves_save_slot_get_date_result_size_one"] = saves_state.source_saves_save_slot_get_date_state("x").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetDateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
