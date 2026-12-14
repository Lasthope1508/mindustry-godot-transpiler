extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sector_a := {"id": 5, "planet_name": "serpulo", "save_present": false}
	var target_a := {"id": 9, "planet_name": "serpulo", "preset_name": "preset9"}
	var slot_a := {"name": "alpha", "is_sector": true, "sector": sector_a, "preset_name": "preset9", "preset": {"sector": target_a, "require_unlock": true}, "file_equals_remap_target": false, "move_throws": false, "info": {"x": 1}, "dest_file": "sector-9.msav", "planet_is_serpulo": true}
	var sector_b := {"id": 3, "planet_name": "erekir", "save_present": true}
	var slot_b := {"name": "beta", "is_sector": true, "sector": sector_b, "preset_name": "", "preset": null}
	var files := [{"file_name": "alpha-backup.msav", "is_save_valid": true, "slot": slot_b}, {"file_name": "bad.msav", "is_save_valid": false, "slot": slot_b}, {"file_name": "throw.msav", "is_save_valid": true, "future_throws": true, "slot": slot_b}, {"file_name": "alpha.msav", "is_save_valid": true, "slot": slot_a}, {"file_name": "beta.msav", "is_save_valid": true, "slot": slot_b}]
	var r: Dictionary = state.source_saves_load_state(files, "alpha", "msav")
	proof["saves_load_ops"] = r.get("ops", [])[0] == ["saves_clear"] and r.get("ops", []).has(["clear_old_megabase_sectors"]) and r.get("ops", []).has(["move_back", "remap_serpulo_5.msav", "sector-9.msav"])
	proof["saves_load_backup_invalid_skip"] = r.get("saves", []).size() == 2
	proof["saves_load_future_throw_skip"] = r.get("ops", []).has(["log_err", "throw.msav"])
	proof["saves_load_last_sector"] = is_same(r.get("last_sector_save"), slot_a)
	proof["saves_load_preset_remap"] = r.get("remaps", []).size() == 1 and r.get("had_serpulo_remaps") == true and r.get("ops", []).has(["put_json_info", "serpulo-s-9-info"])
	proof["saves_load_warn_two_saves"] = r.get("ops", []).has(["log_warn_two_saves", 3, "beta"])
	proof["saves_load_keys"] = r.keys() == ["ops", "saves", "last_sector_save", "remaps", "had_serpulo_remaps"]
	proof["saves_load_repeatable"] = state.source_saves_load_state(files, "alpha", "msav").get("ops") == r.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
