extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.getSector() (N2632):
# Saves.SaveSlot.getSector() (core/src/mindustry/game/Saves.java):
#     public @Nullable Sector getSector(){
#         return meta == null || meta.rules == null ? null : meta.rules.sector;
# Nullable on both levels: meta null OR rules null yields null; the TODO remap sectors comment in Java is recorded here.

	proof["saves_save_slot_get_sector_present"] = saves_state.source_saves_save_slot_get_sector_state(true, true, 7).get("sector") == 7
	proof["saves_save_slot_get_sector_no_meta"] = saves_state.source_saves_save_slot_get_sector_state(false, true, 7).get("sector") == null
	proof["saves_save_slot_get_sector_no_rules"] = saves_state.source_saves_save_slot_get_sector_state(true, false, 7).get("sector") == null
	proof["saves_save_slot_get_sector_neither"] = saves_state.source_saves_save_slot_get_sector_state(false, false, 7).get("sector") == null
	proof["saves_save_slot_get_sector_null_is_nil"] = typeof(saves_state.source_saves_save_slot_get_sector_state(false, false, 7).get("sector")) == TYPE_NIL
	proof["saves_save_slot_get_sector_idempotent"] = saves_state.source_saves_save_slot_get_sector_state(true, true, 7) == saves_state.source_saves_save_slot_get_sector_state(true, true, 7)
	proof["saves_save_slot_get_sector_result_has_key"] = saves_state.source_saves_save_slot_get_sector_state(true, true, 7).has("sector")
	proof["saves_save_slot_get_sector_result_size_one"] = saves_state.source_saves_save_slot_get_sector_state(true, true, 7).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotGetSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
