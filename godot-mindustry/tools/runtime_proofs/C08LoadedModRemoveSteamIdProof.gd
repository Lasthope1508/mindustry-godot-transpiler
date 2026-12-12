extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.LoadedMod.removeSteamID() (N2736, core/src/mindustry/mod/Mods.java)
	var r: Dictionary = state.source_loaded_mod_remove_steam_id_state("mymod")
	proof["loaded_mod_remove_steam_id_key"] = r.get("settings_ops")[0].get("key") == "mymod-steamid"
	proof["loaded_mod_remove_steam_id_op"] = r.get("settings_ops")[0].get("op") == "remove"
	proof["loaded_mod_remove_steam_id_no_value"] = not r.get("settings_ops")[0].has("value")
	proof["loaded_mod_remove_steam_id_empty_name"] = state.source_loaded_mod_remove_steam_id_state("").get("settings_ops")[0].get("key") == "-steamid"
	proof["loaded_mod_remove_steam_id_op_shape"] = r.get("settings_ops")[0].keys() == ["op", "key"]
	proof["loaded_mod_remove_steam_id_no_prefix"] = not r.get("settings_ops")[0].get("key").begins_with("mod-")
	proof["loaded_mod_remove_steam_id_suffix"] = r.get("settings_ops")[0].get("key").ends_with("-steamid")
	proof["loaded_mod_remove_steam_id_single_op"] = r.get("settings_ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModRemoveSteamIdProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
