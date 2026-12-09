extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.hasExternalAssets() (N2633):
# Saves.SaveSlot.hasExternalAssets() (core/src/mindustry/game/Saves.java):
# public boolean hasExternalAssets(){
# return meta.tags.getBool("hasExternalAssets");
# Frame: The tag lookup meta.tags.getBool("hasExternalAssets") is resolved by the frame; GD echoes the boolean.

	proof["saves_save_slot_has_external_assets_basic_true"] = saves_state.source_saves_save_slot_has_external_assets_state(true).get("has_external_assets") == true
	proof["saves_save_slot_has_external_assets_false"] = saves_state.source_saves_save_slot_has_external_assets_state(false).get("has_external_assets") == false
	proof["saves_save_slot_has_external_assets_is_bool"] = typeof(saves_state.source_saves_save_slot_has_external_assets_state(true).get("has_external_assets")) == TYPE_BOOL
	proof["saves_save_slot_has_external_assets_idempotent"] = saves_state.source_saves_save_slot_has_external_assets_state(true) == saves_state.source_saves_save_slot_has_external_assets_state(true)
	proof["saves_save_slot_has_external_assets_returns_bool"] = typeof(saves_state.source_saves_save_slot_has_external_assets_state(false).get("has_external_assets")) == TYPE_BOOL
	proof["saves_save_slot_has_external_assets_result_has_key"] = saves_state.source_saves_save_slot_has_external_assets_state(true).has("has_external_assets")
	proof["saves_save_slot_has_external_assets_result_size_one"] = saves_state.source_saves_save_slot_has_external_assets_state(true).size() == 1
	proof["saves_save_slot_has_external_assets_echo"] = saves_state.source_saves_save_slot_has_external_assets_state(false).get("has_external_assets") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotHasExternalAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
