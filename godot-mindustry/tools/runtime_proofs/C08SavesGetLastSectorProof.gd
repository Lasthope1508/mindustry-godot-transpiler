extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.getLastSector() (N2633):
# Saves.getLastSector() (core/src/mindustry/game/Saves.java):
# public @Nullable SaveSlot getLastSector(){
# return lastSectorSave;
# Frame: @Nullable -- the frame hands the slot id as a Variant, null when there is no last sector save.

	proof["saves_get_last_sector_basic"] = saves_state.source_saves_get_last_sector_state("slot-7").get("last_sector") == "slot-7"
	proof["saves_get_last_sector_null"] = saves_state.source_saves_get_last_sector_state(null).get("last_sector") == null
	proof["saves_get_last_sector_non_null"] = saves_state.source_saves_get_last_sector_state("slot-3").get("last_sector") != null
	proof["saves_get_last_sector_idempotent"] = saves_state.source_saves_get_last_sector_state("slot-7") == saves_state.source_saves_get_last_sector_state("slot-7")
	proof["saves_get_last_sector_result_has_key"] = saves_state.source_saves_get_last_sector_state("slot-7").has("last_sector")
	proof["saves_get_last_sector_result_size_one"] = saves_state.source_saves_get_last_sector_state("slot-7").size() == 1
	proof["saves_get_last_sector_is_string"] = typeof(saves_state.source_saves_get_last_sector_state("slot-7").get("last_sector")) == TYPE_STRING
	proof["saves_get_last_sector_returns_variant"] = saves_state.source_saves_get_last_sector_state("a").get("last_sector") == "a"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesGetLastSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
