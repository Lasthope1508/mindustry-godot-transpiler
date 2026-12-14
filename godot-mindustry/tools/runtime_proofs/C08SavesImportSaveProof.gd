extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var meta: Dictionary = {"build": 150}
	var saves: Array = [{"file": "saves/0.msav", "name": "old"}]
	var result: Dictionary = state.source_saves_import_save_state("imports/my-map.msav", "saves", "msav", ["saves/0.msav"], saves, meta, "previews/save_slot_1.png", true, true, false, "")
	proof["saves_import_save_next_slot_file"] = result.get("slot").get("file") == "saves/1.msav"
	proof["saves_import_save_name_from_source"] = result.get("slot").get("name") == "my-map"
	proof["saves_import_save_appends_and_current"] = result.get("saves").size() == 2 and is_same(result.get("current"), result.get("slot")) and result.get("throws") == false
	proof["saves_import_save_meta_identity"] = is_same(result.get("slot").get("meta"), meta)
	proof["saves_import_save_ops_order"] = result.get("ops") == [["copy_to", "imports/my-map.msav", "saves/1.msav"], ["delete_preview", "previews/save_slot_1.png"], ["set_name", "saves/1.msav", "my-map"], ["add_to_saves", "saves/1.msav"], ["get_meta", "saves/1.msav"]]
	proof["saves_import_save_settings_op"] = result.get("settings_ops") == [{"op": "put", "key": "save-1-name", "value": "my-map"}]
	var thrown: Dictionary = state.source_saves_import_save_state("imports/my-map.msav", "saves", "msav", ["saves/0.msav"], saves, meta, "previews/save_slot_1.png", true, true, true, "disk full")
	proof["saves_import_save_throw_skips_rest"] = thrown.get("throws") == true and thrown.get("error") == "IOException: disk full" and thrown.get("slot") == null and thrown.get("current") == null and thrown.get("saves").size() == 1 and thrown.get("ops") == [["copy_to", "imports/my-map.msav", "saves/1.msav"]]
	proof["saves_import_save_input_not_mutated"] = saves.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesImportSaveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
