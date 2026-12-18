extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func file_desc(overrides: Dictionary) -> Dictionary:
	var f: Dictionary = {"path": "mods/alpha.jar", "name": "alpha.jar", "ext": "jar", "is_directory": false, "meta_children": [], "meta_throws": false, "meta": {"name": "alpha", "internal_name": "alpha"}, "load_throws": null, "loaded_null": false, "supported": true, "should_be_enabled": true}
	for key in overrides:
		f[key] = overrides[key]
	return f


func call_load(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {
		"local_files": [file_desc({})],
		"workshop_files": [],
		"resolved_entries": [{"key": "alpha", "state": "enabled"}],
		"initial_mods": [],
	}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_mods_load_all_state(a["local_files"], a["workshop_files"], a["resolved_entries"], a["initial_mods"])


func _ready() -> void:
	var proof: Dictionary = {}

	var locals: Array = [
		file_desc({"path": "mods/a.jar", "name": "a.jar", "ext": "jar", "meta": {"name": "a", "internal_name": "a"}}),
		file_desc({"path": "mods/b.zip", "name": "b.zip", "ext": "zip", "meta": {"name": "b", "internal_name": "b"}}),
		file_desc({"path": "mods/cdir", "name": "cdir", "ext": "", "is_directory": true, "meta_children": ["plugin.hjson"], "meta": {"name": "c", "internal_name": "c"}}),
		file_desc({"path": "mods/ddir", "name": "ddir", "ext": "", "is_directory": true, "meta_children": ["readme.txt"], "meta": {"name": "d", "internal_name": "d"}}),
		file_desc({"path": "mods/e.txt", "name": "e.txt", "ext": "txt", "meta": {"name": "e", "internal_name": "e"}}),
		file_desc({"path": "mods/f.jar", "name": "f.jar", "ext": "jar", "is_directory": true, "meta_children": [], "meta": {"name": "f", "internal_name": "f"}}),
	]
	var r0: Dictionary = call_load({"local_files": locals, "workshop_files": [file_desc({"path": "workshop/9", "name": "9", "ext": "", "is_directory": true, "meta_children": [], "meta": {"name": "w", "internal_name": "w"}})], "resolved_entries": []})
	proof["load_all_candidates"] = r0.get("candidates") == ["mods/a.jar", "mods/b.zip", "mods/cdir", "mods/f.jar", "workshop/9"] and r0.get("metas") == ["a", "b", "c", "f", "w"] and r0.get("ops").has(["find_meta", "mods/cdir", "root"]) and r0.get("ops").has(["find_meta", "mods/a.jar", "zip"]) and r0.get("ops").has(["meta_checked", "mods/a.jar", false]) and r0.get("ops").has(["meta_checked", "mods/cdir", true]) and r0.get("ops").has(["meta_checked", "mods/f.jar", false])

	var r1: Dictionary = call_load({"local_files": [
		file_desc({"path": "mods/x.jar", "name": "x.jar", "meta_throws": true}),
		file_desc({"path": "mods/y.jar", "name": "y.jar", "meta": null}),
		file_desc({"path": "mods/z.jar", "name": "z.jar", "meta": {"name": null, "internal_name": "z"}}),
		file_desc({"path": "mods/ok.jar", "name": "ok.jar", "meta": {"name": "ok", "internal_name": "ok"}}),
	], "resolved_entries": [{"key": "ok", "state": "disabled"}]})
	proof["load_all_meta_skip"] = r1.get("metas") == ["ok"] and r1.get("mapping") == {"ok": "mods/ok.jar"} and r1.get("ops").has(["load_mod", "mods/ok.jar", false, false]) and r1.get("mods").size() == 1 and r1.get("mods")[0].get("state") == "disabled"

	var r2: Dictionary = call_load({"local_files": [
		file_desc({"path": "mods/first.jar", "name": "first.jar", "meta": {"name": "dup", "internal_name": "dup"}}),
		file_desc({"path": "mods/second.jar", "name": "second.jar", "meta": {"name": "dup2", "internal_name": "dup"}}),
	], "resolved_entries": [{"key": "dup", "state": "enabled"}]})
	proof["load_all_duplicate_mapping"] = r2.get("metas") == ["dup", "dup"] and r2.get("mapping").get("dup") == "mods/second.jar" and r2.get("ops").has(["load_mod", "mods/second.jar", false, true]) and not r2.get("ops").has(["load_mod", "mods/first.jar", false, true])

	var r3: Dictionary = call_load({"local_files": [], "workshop_files": [file_desc({"path": "workshop/12345", "name": "12345", "ext": "", "is_directory": true, "meta": {"name": "steammod", "internal_name": "steammod"}})], "resolved_entries": [{"key": "steammod", "state": "enabled"}]})
	proof["load_all_steam_success"] = r3.get("ops").has(["log_debug_loading", "workshop/12345"]) and r3.get("ops").has(["add_steam_id", "steammod", "12345"]) and r3.get("ops").has(["set_last_ordered_mods", null]) and r3.get("mods")[0].get("steam_ids") == ["12345"] and r3.get("mods")[0].get("state") == "enabled" and r3.get("thrown") == null

	var r4: Dictionary = call_load({"local_files": [file_desc({"path": "mods/plugin.jar", "name": "plugin.jar", "meta": {"name": "plug", "internal_name": "plug"}, "load_throws": {"class_name": "java.lang.ClassNotFoundException", "message": "mindustry.plugin.Plugin"}})], "resolved_entries": [{"key": "plug", "state": "enabled"}]})
	proof["load_all_plugin_outdated"] = r4.get("ops").has(["log_warn", "Plugin 'plugin.jar' is outdated and needs to be ported to v7! Update its main class to inherit from 'mindustry.mod.Plugin'."]) and r4.get("mods").is_empty() and r4.get("ops").has(["sort_mods"]) and r4.get("ops").has(["build_files"])

	var r5: Dictionary = call_load({"local_files": [
		file_desc({"path": "mods/bad.jar", "name": "bad.jar", "meta": {"name": "bad", "internal_name": "bad"}, "load_throws": {"class_name": "java.lang.RuntimeException", "message": "boom"}}),
		file_desc({"path": "mods/cnfe.jar", "name": "cnfe.jar", "meta": {"name": "cnfe", "internal_name": "cnfe"}, "load_throws": {"class_name": "java.lang.ClassNotFoundException", "message": "other.Class"}}),
	], "workshop_files": [file_desc({"path": "workshop/777", "name": "777", "ext": "", "is_directory": true, "meta": {"name": "wbad", "internal_name": "wbad"}, "load_throws": {"class_name": "java.lang.RuntimeException", "message": "wboom"}})], "resolved_entries": [{"key": "bad", "state": "enabled"}, {"key": "cnfe", "state": "enabled"}, {"key": "wbad", "state": "enabled"}]})
	proof["load_all_load_errors"] = r5.get("ops").has(["log_err", "Failed to load mod file mods/bad.jar. Skipping."]) and r5.get("ops").has(["log_err", "Failed to load mod file mods/cnfe.jar. Skipping."]) and r5.get("ops").has(["log_err", "Failed to load mod workshop file workshop/777. Skipping."]) and r5.get("ops").has(["log_err_exception", "java.lang.RuntimeException", "boom"]) and r5.get("mods").is_empty()

	var r6: Dictionary = call_load({"local_files": [
		file_desc({"path": "mods/unsup.jar", "name": "unsup.jar", "meta": {"name": "unsup", "internal_name": "unsup"}, "supported": false, "should_be_enabled": false}),
		file_desc({"path": "mods/off.jar", "name": "off.jar", "meta": {"name": "off", "internal_name": "off"}, "supported": true, "should_be_enabled": false}),
	], "resolved_entries": [{"key": "unsup", "state": "enabled"}, {"key": "off", "state": "enabled"}], "initial_mods": [{"name": "pre", "state": "disabled", "supported": false, "should_be_enabled": false, "steam_ids": []}]})
	proof["load_all_state_resolution"] = r6.get("mods")[0].get("state") == "disabled" and r6.get("mods")[1].get("state") == "unsupported" and r6.get("mods")[2].get("state") == "disabled" and r6.get("ops").has(["update_dependencies", "pre"]) and r6.get("ops").has(["is_supported_checked", "unsup", true]) and r6.get("ops").has(["should_be_enabled_checked", "unsup", false]) and r6.get("ops").has(["is_supported_checked", "pre", false]) and r6.get("ops").find(["sort_mods"]) < r6.get("ops").find(["build_files"])

	var r7: Dictionary = call_load({"local_files": [file_desc({"meta": {"name": "alpha", "internal_name": "alpha"}, "load_throws": {"class_name": "java.lang.ClassNotFoundException", "message": null}})]})
	var r7b: Dictionary = call_load({"resolved_entries": [{"key": "ghost", "state": "enabled", "missing_load_throws": {"class_name": "java.lang.NullPointerException", "message": "no file"}}]})
	proof["load_all_abort_cases"] = r7.get("thrown") != null and r7.get("thrown").get("type") == "NullPointerException" and not r7.get("ops").has(["sort_mods"]) and r7b.get("ops").has(["load_mod", null, false, true]) and r7b.get("ops").has(["log_err", "Failed to load mod file null. Skipping."]) and r7b.get("thrown") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
