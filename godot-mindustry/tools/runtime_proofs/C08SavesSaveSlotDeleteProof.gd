extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var slot: Dictionary = {"file": "saves/1.msav", "name": "mine"}
	var twin: Dictionary = {"file": "saves/1.msav", "name": "mine"}
	var other: Dictionary = {"file": "saves/0.msav", "name": "old"}
	var saves: Array = [other, twin, slot]
	var result: Dictionary = state.source_saves_save_slot_delete_state(slot, "saves/1.msav", "saves/1.msav.backup", true, saves, slot, "previews/save_slot_1.png.spreview", true)
	proof["saves_delete_backup_first"] = result.get("ops").front() == ["delete_backup", "saves/1.msav.backup"]
	var no_backup: Dictionary = state.source_saves_save_slot_delete_state(slot, "saves/1.msav", "saves/1.msav.backup", false, saves, other, "previews/save_slot_1.png.spreview", false)
	proof["saves_delete_no_backup_skips"] = no_backup.get("ops").front() == ["delete_file", "saves/1.msav"] and no_backup.get("ops").size() == 2
	proof["saves_delete_file_and_remove_ops"] = result.get("ops")[1] == ["delete_file", "saves/1.msav"] and result.get("ops")[2] == ["remove_from_saves", "saves/1.msav"]
	proof["saves_delete_identity_removal"] = result.get("saves").size() == 2 and is_same(result.get("saves")[1], twin)
	proof["saves_delete_current_nulled"] = result.get("current") == null
	proof["saves_delete_current_kept"] = is_same(no_backup.get("current"), other)
	proof["saves_delete_unload_last"] = result.get("ops").back() == ["unload", "previews/save_slot_1.png.spreview"] and result.get("ops").size() == 4
	proof["saves_delete_input_not_mutated"] = saves.size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSlotDeleteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
