extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Saves.SaveSlot.setAutosave(boolean) (N2736, core/src/mindustry/game/Saves.java)
	var r: Dictionary = state.source_saves_save_slot_set_autosave_state("/saves/slot_3.msav", true)
	proof["saves_save_slot_set_autosave_key"] = r.get("settings_ops")[0].get("key") == "save-slot_3-autosave"
	proof["saves_save_slot_set_autosave_true"] = r.get("settings_ops")[0].get("value") == true
	proof["saves_save_slot_set_autosave_false"] = state.source_saves_save_slot_set_autosave_state("/saves/slot_3.msav", false).get("settings_ops")[0].get("value") == false
	proof["saves_save_slot_set_autosave_dotted"] = state.source_saves_save_slot_set_autosave_state("/saves/a.b.msav", true).get("settings_ops")[0].get("key") == "save-a.b-autosave"
	proof["saves_save_slot_set_autosave_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["saves_save_slot_set_autosave_index_sibling"] = "save-" + state.source_saves_save_slot_index_state("/saves/slot_3.msav").get("index") + "-autosave" == r.get("settings_ops")[0].get("key")
	proof["saves_save_slot_set_autosave_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-autosave")
	proof["saves_save_slot_set_autosave_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotSetAutosaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
