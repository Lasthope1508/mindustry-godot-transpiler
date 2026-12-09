extends Node

const saves_state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Saves.SaveSlot.index() (N2632):
# Saves.SaveSlot.index() (core/src/mindustry/game/Saves.java):
#     private String index(){
#         return file.nameWithoutExtension();
# index() is PRIVATE (Saves.java:369) -- register it as a private accessor, the Administration.debug / GameService.campaign precedent.

	proof["saves_save_slot_index_simple"] = saves_state.source_saves_save_slot_index_state("saves/save1.msave").get("index") == "save1"
	proof["saves_save_slot_index_nested"] = saves_state.source_saves_save_slot_index_state("dir/sub/save2.msave").get("index") == "save2"
	proof["saves_save_slot_index_no_ext"] = saves_state.source_saves_save_slot_index_state("save3").get("index") == "save3"
	proof["saves_save_slot_index_is_string"] = typeof(saves_state.source_saves_save_slot_index_state("saves/save1.msave").get("index")) == TYPE_STRING
	proof["saves_save_slot_index_idempotent"] = saves_state.source_saves_save_slot_index_state("saves/save1.msave") == saves_state.source_saves_save_slot_index_state("saves/save1.msave")
	proof["saves_save_slot_index_returns_string"] = typeof(saves_state.source_saves_save_slot_index_state("a/b.msave").get("index")) == TYPE_STRING
	proof["saves_save_slot_index_result_has_key"] = saves_state.source_saves_save_slot_index_state("a/b.msave").has("index")
	proof["saves_save_slot_index_result_size_one"] = saves_state.source_saves_save_slot_index_state("a/b.msave").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotIndexProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
