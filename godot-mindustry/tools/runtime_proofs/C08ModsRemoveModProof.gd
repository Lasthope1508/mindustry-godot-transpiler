extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mod := {"name": "alpha", "loader_present": true, "android": false, "close_throws": true, "root_is_zip": true, "file_is_directory": false, "file_delete_result": true, "state": "enabled"}
	var other := {"name": "beta"}
	var r: Dictionary = state.source_mods_remove_mod_state(mod, [mod, other], [other, mod], false)
	proof["mods_remove_mod_ops"] = r.get("ops") == [["close_loader"], ["log_err"], ["root_delete"], ["file_delete"], ["remove_mod"], ["remove_new_import"], ["dispose"]]
	proof["mods_remove_mod_removed_identity"] = r.get("mods") == [other] and r.get("new_imports") == [other] and is_same(r.get("mods", [null])[0], other)
	proof["mods_remove_mod_reload_set"] = r.get("requires_reload") == true and r.get("deleted") == true and r.get("error_message") == null
	var mod2 := {"name": "alpha", "loader_present": true, "android": true, "cache_dir_exists": true, "cache_delete_result": false, "root_is_zip": false, "file_is_directory": true, "file_delete_result": true, "state": "enabled"}
	var r2: Dictionary = state.source_mods_remove_mod_state(mod2, [mod2], [mod2], false)
	proof["mods_remove_mod_android_cache_fail"] = r2.get("deleted") == false and r2.get("error_message") == "@mod.delete.error" and r2.get("mods") == [mod2] and r2.get("requires_reload") == false
	var mod3 := {"name": "alpha", "loader_present": false, "root_is_zip": false, "file_is_directory": false, "file_delete_result": true, "state": "disabled"}
	var r3: Dictionary = state.source_mods_remove_mod_state(mod3, [mod3], [], false)
	proof["mods_remove_mod_disabled_no_reload"] = r3.get("ops") == [["file_delete"], ["remove_mod"], ["remove_new_import"], ["dispose"]] and r3.get("requires_reload") == false
	proof["mods_remove_mod_keys"] = r.keys() == ["ops", "deleted", "error_message", "mods", "new_imports", "requires_reload"]
	proof["mods_remove_mod_repeatable"] = state.source_mods_remove_mod_state(mod, [mod, other], [other, mod], false).get("ops") == r.get("ops")
	proof["mods_remove_mod_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsRemoveModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
