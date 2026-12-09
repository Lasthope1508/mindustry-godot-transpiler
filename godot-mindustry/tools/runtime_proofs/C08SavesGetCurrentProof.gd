extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.getCurrent() (N2633):
# Saves.getCurrent() (core/src/mindustry/game/Saves.java):
# public @Nullable SaveSlot getCurrent(){
# return current;
# Frame: @Nullable -- the frame hands the slot id as a Variant, null when no save is current.

	proof["saves_get_current_basic"] = saves_state.source_saves_get_current_state("slot-2").get("current") == "slot-2"
	proof["saves_get_current_null"] = saves_state.source_saves_get_current_state(null).get("current") == null
	proof["saves_get_current_non_null"] = saves_state.source_saves_get_current_state("slot-2").get("current") != null
	proof["saves_get_current_idempotent"] = saves_state.source_saves_get_current_state("slot-2") == saves_state.source_saves_get_current_state("slot-2")
	proof["saves_get_current_result_has_key"] = saves_state.source_saves_get_current_state("slot-2").has("current")
	proof["saves_get_current_result_size_one"] = saves_state.source_saves_get_current_state("slot-2").size() == 1
	proof["saves_get_current_is_string"] = typeof(saves_state.source_saves_get_current_state("slot-2").get("current")) == TYPE_STRING
	proof["saves_get_current_returns_variant"] = saves_state.source_saves_get_current_state("b").get("current") == "b"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetCurrentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
