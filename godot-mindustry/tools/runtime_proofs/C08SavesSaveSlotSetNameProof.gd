extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Saves.SaveSlot.setName(String) (N2736, core/src/mindustry/game/Saves.java)
	var r: Dictionary = state.source_saves_save_slot_set_name_state("/saves/slot_3.msav", "base")
	proof["saves_save_slot_set_name_key"] = r.get("settings_ops")[0].get("key") == "save-slot_3-name"
	proof["saves_save_slot_set_name_value"] = r.get("settings_ops")[0].get("value") == "base"
	proof["saves_save_slot_set_name_null"] = state.source_saves_save_slot_set_name_state("/saves/slot_3.msav", null).get("settings_ops")[0].get("value") == null
	proof["saves_save_slot_set_name_dotted"] = state.source_saves_save_slot_set_name_state("/saves/a.b.msav", "x").get("settings_ops")[0].get("key") == "save-a.b-name"
	proof["saves_save_slot_set_name_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key", "value"]
	proof["saves_save_slot_set_name_index_sibling"] = "save-" + state.source_saves_save_slot_index_state("/saves/slot_3.msav").get("index") + "-name" == r.get("settings_ops")[0].get("key")
	proof["saves_save_slot_set_name_empty"] = state.source_saves_save_slot_set_name_state("/saves/slot_3.msav", "").get("settings_ops")[0].get("value") == ""
	proof["saves_save_slot_set_name_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotSetNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
