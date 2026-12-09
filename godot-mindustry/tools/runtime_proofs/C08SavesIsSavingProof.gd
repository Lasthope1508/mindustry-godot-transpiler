extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.isSaving() (N2633):
# Saves.isSaving() (core/src/mindustry/game/Saves.java):
# public boolean isSaving(){
# return saving;
# Frame: saving is a plain field read; the async save task that clears it is outside the frame.

	proof["saves_is_saving_basic_true"] = saves_state.source_saves_is_saving_state(true).get("is_saving") == true
	proof["saves_is_saving_false"] = saves_state.source_saves_is_saving_state(false).get("is_saving") == false
	proof["saves_is_saving_is_bool"] = typeof(saves_state.source_saves_is_saving_state(true).get("is_saving")) == TYPE_BOOL
	proof["saves_is_saving_idempotent"] = saves_state.source_saves_is_saving_state(true) == saves_state.source_saves_is_saving_state(true)
	proof["saves_is_saving_returns_bool"] = typeof(saves_state.source_saves_is_saving_state(false).get("is_saving")) == TYPE_BOOL
	proof["saves_is_saving_result_has_key"] = saves_state.source_saves_is_saving_state(true).has("is_saving")
	proof["saves_is_saving_result_size_one"] = saves_state.source_saves_is_saving_state(true).size() == 1
	proof["saves_is_saving_echo_false"] = saves_state.source_saves_is_saving_state(false).get("is_saving") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesIsSavingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
