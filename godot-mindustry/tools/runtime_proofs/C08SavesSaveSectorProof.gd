extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var created: Dictionary = state.source_saves_save_sector_state(null, "saves", "serpulo", 27, "msav", [{"file": "saves/0.msav", "name": "old"}])
	proof["saves_save_sector_creates_slot"] = created.get("sector_save").get("file") == "saves/sector-serpulo-27.msav"
	proof["saves_save_sector_name_from_file"] = created.get("sector_save").get("name") == "sector-serpulo-27"
	proof["saves_save_sector_appends"] = created.get("saves").size() == 2 and created.get("saves")[1] == created.get("sector_save")
	proof["saves_save_sector_ops_created"] = created.get("ops") == [["create_slot", "saves/sector-serpulo-27.msav"], ["set_name", "saves/sector-serpulo-27.msav", "sector-serpulo-27"], ["add_to_saves", "saves/sector-serpulo-27.msav"], ["set_autosave", "saves/sector-serpulo-27.msav", true], ["slot_save", "saves/sector-serpulo-27.msav"]]
	proof["saves_save_sector_settings_ops"] = created.get("settings_ops") == [{"op": "put", "key": "save-sector-serpulo-27-name", "value": "sector-serpulo-27"}, {"op": "put", "key": "last-sector-save", "value": "sector-serpulo-27"}]
	var existing_slot: Dictionary = {"file": "saves/sector-serpulo-27.msav", "name": "custom"}
	var existing: Dictionary = state.source_saves_save_sector_state(existing_slot, "saves", "serpulo", 27, "msav", [existing_slot])
	proof["saves_save_sector_existing_kept"] = is_same(existing.get("sector_save"), existing_slot) and existing.get("saves").size() == 1
	proof["saves_save_sector_existing_ops"] = existing.get("ops") == [["set_autosave", "saves/sector-serpulo-27.msav", true], ["slot_save", "saves/sector-serpulo-27.msav"]] and existing.get("settings_ops") == [{"op": "put", "key": "last-sector-save", "value": "custom"}]
	proof["saves_save_sector_last_is_slot"] = is_same(created.get("last_sector_save"), created.get("sector_save")) and is_same(existing.get("last_sector_save"), existing_slot)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesSaveSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
