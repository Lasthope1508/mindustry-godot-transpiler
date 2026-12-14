extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mods := [{"name": "alpha", "meta_name": "Alpha", "scripts_exists": true, "script_files": ["only.js"], "main_exists": true, "main_is_directory": false, "run_throws": false}, {"name": "beta", "meta_name": "Beta", "scripts_exists": true, "script_files": ["a.js", "main.js"], "main_exists": false, "main_is_directory": false, "run_throws": false}, {"name": "gamma", "meta_name": "Gamma", "scripts_exists": false, "script_files": [], "main_exists": false, "main_is_directory": false, "run_throws": false}]
	var r: Dictionary = state.source_mods_load_scripts_state(false, mods, false)
	proof["mods_load_scripts_ops"] = r.get("ops") == [["set_current_mod", "alpha"], ["create_scripts"], ["run", "alpha", "only.js"], ["set_current_mod", "beta"], ["post_log_err", "No main.js found for mod Beta."], ["set_current_mod", null]]
	proof["mods_load_scripts_created_and_cleared"] = r.get("scripts_present") == true and r.get("current_mod_cleared") == true
	var r2: Dictionary = state.source_mods_load_scripts_state(true, mods, false)
	proof["mods_load_scripts_skip_no_finally"] = r2.get("ops") == [] and r2.get("current_mod_cleared") == false and r2.get("scripts_present") == false
	var mods2 := [{"name": "alpha", "meta_name": "Alpha", "scripts_exists": true, "script_files": ["a.js", "b.js"], "main_exists": true, "main_is_directory": false, "run_throws": true}]
	var r3: Dictionary = state.source_mods_load_scripts_state(false, mods2, true)
	proof["mods_load_scripts_throw_posted"] = r3.get("ops") == [["set_current_mod", "alpha"], ["run", "alpha", "main.js"], ["post_log_err", "Error loading main script main.js for mod Alpha."], ["post_log_err_exception"], ["set_current_mod", null]]
	proof["mods_load_scripts_no_recreate"] = not r3.get("ops", []).has(["create_scripts"])
	proof["mods_load_scripts_keys"] = r.keys() == ["ops", "scripts_present", "current_mod_cleared"]
	proof["mods_load_scripts_repeatable"] = state.source_mods_load_scripts_state(false, mods, false).get("ops") == r.get("ops")
	proof["mods_load_scripts_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadScriptsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
