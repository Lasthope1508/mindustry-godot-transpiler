extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func meta_desc(overrides: Dictionary) -> Dictionary:
	var m: Dictionary = {"name": "Alpha Mod", "main": null, "hidden": false, "version": "1.0", "java": false, "min_major": 999, "legacy_compatible": false, "blacklisted": false}
	for key in overrides:
		m[key] = overrides[key]
	return m


func call_load(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {"source": {"path": "mods/alpha.zip", "is_directory": false, "root_path": "mods/alpha.zip", "meta": meta_desc({})}, "overwrite": false, "initialize": true, "mods": [], "env": {"main_file_exists": true}}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_mods_load_mod_state(a["source"], a["overwrite"], a["initialize"], a["mods"], a["env"])


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = call_load({"source": {"path": "mods/x.zip", "is_directory": false, "root_path": "mods/x.zip", "meta": null}})
	var r0b: Dictionary = call_load({"source": {"path": "mods/x", "is_directory": true, "root_path": "mods/x", "meta": null}})
	proof["load_mod_no_meta"] = r0.get("thrown").get("message") == "Invalid file: No mod.json found." and r0.get("ops").has(["log_warn", "Mod mods/x.zip doesn't have a '[mod/plugin].[h]json' file, skipping."]) and r0.get("ops").has(["root_zip_delete", "mods/x.zip"]) and not r0b.get("ops").has(["root_zip_delete", "mods/x"]) and r0.get("loaded_mod") == null

	var dup: Array = [{"name": "alpha-mod", "has_steam_id": false, "loader": "old-loader", "root_is_zip": true, "root_path": "mods/old.zip", "file_path": "mods/old.zip", "file_is_directory": false, "file_name_without_extension": "old"}]
	var r1: Dictionary = call_load({"mods": dup})
	var r1b: Dictionary = call_load({"mods": [{"name": "alpha-mod", "has_steam_id": true, "loader": "l", "root_is_zip": false, "root_path": "r", "file_path": "f", "file_is_directory": true, "file_name_without_extension": "f"}], "overwrite": true})
	proof["load_mod_duplicate"] = r1.get("thrown").get("message") == "A mod with the name 'alpha-mod' is already imported." and r1.get("ops").has(["overwrite_gate", false, false, null]) and r1b.get("thrown") != null and r1b.get("ops").has(["overwrite_gate", true, true, true]) and r1.get("mods_remaining") == ["alpha-mod"]

	var r2: Dictionary = call_load({"mods": dup, "overwrite": true})
	var r2b: Dictionary = call_load({"mods": [{"name": "alpha-mod", "has_steam_id": false, "loader": "old-loader", "root_is_zip": false, "root_path": "mods/old", "file_path": "mods/old", "file_is_directory": true, "file_name_without_extension": "old"}], "overwrite": true, "env": {"android": true, "cache_path": "/cache", "main_file_exists": true}})
	proof["load_mod_overwrite"] = r2.get("thrown") == null and r2.get("mods_remaining").is_empty() and r2.get("ops").find(["close_loader", "old-loader"]) < r2.get("ops").find(["root_delete", "mods/old.zip"]) and r2.get("ops").find(["delete_file", "mods/old.zip"]) < r2.get("ops").find(["mods_remove", "alpha-mod"]) and r2b.get("ops").has(["delete_directory", "/cache/mods/old"]) and r2b.get("ops").has(["delete_directory", "mods/old"]) and r2b.get("ops").has(["main_file", "mods/alpha.zip/classes.dex"])

	var r3: Dictionary = call_load({"env": {"main_file_exists": false}})
	var r3b: Dictionary = call_load({"source": {"path": "mods/alpha.zip", "is_directory": false, "root_path": "mods/alpha.zip", "meta": meta_desc({"java": true, "min_major": 0})}, "env": {"main_file_exists": false, "headless": true, "min_java_mod_game_version": 999}})
	var r3c: Dictionary = call_load({"initialize": false})
	proof["load_mod_gate_closed"] = r3.get("loaded_mod").get("main") == null and r3.get("loaded_mod").get("loader") == null and r3.get("ops").has(["gate_leg", "exists_or_java", false, true]) and not r3.get("ops").has(["load_jar", "mods/alpha.zip"]) and r3b.get("loaded_mod").get("main") == "alphamod.AlphaModMod" and r3b.get("ops").has(["gate_leg", "major_or_headless_or_legacy", true, true, false]) and r3c.get("loaded_mod").get("main") == null and r3c.get("ops").has(["gate_leg", "initialize", false, true])

	var r4: Dictionary = call_load({"env": {"main_file_exists": true, "main_is_plugin": true, "superclass_name": "mindustry.mod.Plugin"}})
	proof["load_mod_gate_open"] = r4.get("loaded_mod").get("main") == "alphamod.AlphaModMod" and r4.get("loaded_mod").get("main_class") == "alphamod.AlphaModMod" and r4.get("loaded_mod").get("meta_hidden") == true and r4.get("ops").has(["main_file", "mods/alpha.zip/alphamod/AlphaModMod.class"]) and r4.get("ops").find(["load_jar", "mods/alpha.zip"]) < r4.get("ops").find(["class_for_name", "alphamod.AlphaModMod", "loader:alpha-mod"]) and r4.get("ops").find(["metas_put", "alphamod.AlphaModMod", "Alpha Mod"]) < r4.get("ops").find(["new_instance", "alphamod.AlphaModMod"])

	var r5: Dictionary = call_load({"env": {"main_file_exists": true, "ios": true}})
	proof["load_mod_ios_throw"] = r5.get("thrown").get("message") == "Java class mods are not supported on iOS." and r5.get("ops").has(["root_zip_delete", "mods/alpha.zip"]) and not r5.get("ops").has(["load_jar", "mods/alpha.zip"])

	var r6: Dictionary = call_load({"env": {"main_file_exists": true, "superclass_loader_same": false}})
	var r6b: Dictionary = call_load({"env": {"main_file_exists": true, "superclass_name": "java.lang.Object", "superclass_loader_same": false, "constructor_throws": {"type": "java.lang.NoSuchMethodException", "message": "no ctor"}}})
	proof["load_mod_bad_superclass"] = r6.get("thrown").get("type") == "ModLoadException" and r6.get("thrown").get("message").begins_with("This mod/plugin has loaded Mindustry dependencies") and not r6.get("ops").has(["metas_put", "alphamod.AlphaModMod", "Alpha Mod"]) and r6b.get("thrown").get("type") == "java.lang.NoSuchMethodException" and r6b.get("ops").has(["superclass_check", "java.lang.Object", false, null])

	var r7: Dictionary = call_load({"source": {"path": "mods/alpha.zip", "is_directory": false, "root_path": "mods/alpha.zip", "meta": meta_desc({"version": "2.0\ndescription here"})}, "env": {"main_file_exists": false, "skip_mod_loading": true}})
	var r7b: Dictionary = call_load({})
	proof["load_mod_version_settings_log"] = r7.get("loaded_mod").get("meta_version") == "2.0" and r7.get("settings").get("mod-alpha-mod-enabled") == false and r7.get("ops").has(["settings_put", "mod-alpha-mod-enabled", false]) and not r7.get("ops").has(["log_info", "Loading mod: Alpha Mod"]) and r7b.get("ops").has(["log_info", "Loading mod: Alpha Mod"]) and r7b.get("loaded_mod").get("meta_version") == "1.0"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
