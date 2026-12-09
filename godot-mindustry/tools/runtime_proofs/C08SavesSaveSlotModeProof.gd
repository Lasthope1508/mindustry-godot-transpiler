extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.mode() (N2632):
# Saves.SaveSlot.mode() (core/src/mindustry/game/Saves.java):
#     public Gamemode mode(){
#         return meta.rules.mode();
# Rules.mode() is resolved by the frame to a Gamemode name; GD echoes it.

	proof["saves_save_slot_mode_sandbox"] = saves_state.source_saves_save_slot_mode_state("sandbox").get("mode") == "sandbox"
	proof["saves_save_slot_mode_survival"] = saves_state.source_saves_save_slot_mode_state("survival").get("mode") == "survival"
	proof["saves_save_slot_mode_empty"] = saves_state.source_saves_save_slot_mode_state("").get("mode") == ""
	proof["saves_save_slot_mode_is_string"] = typeof(saves_state.source_saves_save_slot_mode_state("sandbox").get("mode")) == TYPE_STRING
	proof["saves_save_slot_mode_idempotent"] = saves_state.source_saves_save_slot_mode_state("sandbox") == saves_state.source_saves_save_slot_mode_state("sandbox")
	proof["saves_save_slot_mode_returns_string"] = typeof(saves_state.source_saves_save_slot_mode_state("sandbox").get("mode")) == TYPE_STRING
	proof["saves_save_slot_mode_result_has_key"] = saves_state.source_saves_save_slot_mode_state("sandbox").has("mode")
	proof["saves_save_slot_mode_result_size_one"] = saves_state.source_saves_save_slot_mode_state("sandbox").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotModeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
