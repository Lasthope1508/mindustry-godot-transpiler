extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _base() -> Dictionary:
	return {"error": "java.lang.RuntimeException: boom\n\tat x", "cause": null, "mods": [], "version_build": 146, "report_issue_url": "https://example.invalid/issues", "version_combined": "146", "build_date": "unknown", "headless": false, "date_string": "December 24, 2026 03:00:00 AM", "os_name": "Linux", "os_arch_bits": 64, "os_arch": "amd64", "graphics_present": true, "gl_version": "4.6", "is_android": false, "is_ios": false, "app_present": true, "app_version": 34, "java_version": "17.0", "max_memory": 1610612736, "cores": 8, "state_present": true, "state_data_present": true, "patches": []}


func _call(overrides: Dictionary) -> Dictionary:
	var d := _base()
	d.merge(overrides, true)
	return state.source_crash_handler_create_report_state(d["error"], d["cause"], d["mods"], d["version_build"], d["report_issue_url"], d["version_combined"], d["build_date"], d["headless"], d["date_string"], d["os_name"], d["os_arch_bits"], d["os_arch"], d["graphics_present"], d["gl_version"], d["is_android"], d["is_ios"], d["app_present"], d["app_version"], d["java_version"], d["max_memory"], d["cores"], d["state_present"], d["state_data_present"], d["patches"])


func _ready() -> void:
	var proof: Dictionary = {}
	var vanilla := _call({})
	proof["vanilla_report_exact"] = vanilla.get("report") == "Mindustry has crashed. How unfortunate.\nReport this at https://example.invalid/issues\n\nVersion: 146\nDate: December 24, 2026 03:00:00 AM\nOS: Linux x64 (amd64)\nGL Version: 4.6\nJava Version: 17.0\nRuntime Available Memory: 1536mb\nCores: 8\nMods: none (vanilla)\n\n\njava.lang.RuntimeException: boom\n\tat x" and vanilla.get("report_issue_included") == true
	var cause := _call({"cause": {"display_name": "Foo Mod", "name": "foo", "version": "1.2"}, "mods": [{"name": "foo", "version": "1.2", "should_be_enabled": true, "is_supported": true}]})
	proof["cause_report_and_likely_cause"] = str(cause.get("report")).begins_with("The mod 'Foo Mod' (foo) has caused Mindustry to crash.\nVersion: 146\n") and str(cause.get("report")).contains("Likely Cause: Foo Mod (foo v1.2)\nMods: foo:1.2\n") and cause.get("report_issue_included") == false and cause.get("build_evaluated") == false
	var dev_build := _call({"version_build": -1})
	var null_mods := _call({"mods": null})
	proof["report_issue_line_conditions"] = dev_build.get("report_issue_included") == false and dev_build.get("mods_size_evaluated") == true and dev_build.get("build_evaluated") == true and not str(dev_build.get("report")).contains("Report this at") and null_mods.get("report_issue_included") == false
	proof["mods_null_no_mod_init"] = str(null_mods.get("report")).contains("\n<no mod init>\n") and not str(null_mods.get("report")).contains("Mods:") and null_mods.get("mods_size_evaluated") == false and null_mods.get("build_evaluated") == false
	var filtered := _call({"mods": [{"name": "a", "version": "1", "should_be_enabled": true, "is_supported": true}, {"name": "b", "version": "2", "should_be_enabled": false, "is_supported": true}, {"name": "c", "version": "3", "should_be_enabled": true, "is_supported": false}, {"name": "d", "version": "4", "should_be_enabled": true, "is_supported": true}]})
	var all_filtered := _call({"mods": [{"name": "b", "version": "2", "should_be_enabled": false, "is_supported": true}]})
	proof["enabled_mods_filter_join"] = str(filtered.get("report")).contains("Mods: a:1, d:4\n") and str(all_filtered.get("report")).contains("Mods: none (vanilla)\n")
	var built := _call({"build_date": "2026-12-24", "headless": true})
	var server := _call({"headless": true})
	proof["unknown_build_date_and_headless"] = str(built.get("report")).contains("Version: 146 (Built 2026-12-24) (Server)\n") and str(server.get("report")).contains("Version: 146 (Server)\n") and not str(vanilla.get("report")).contains("(Built")
	var no_graphics := _call({"graphics_present": false})
	var no_gl := _call({"gl_version": null})
	var android := _call({"is_android": true})
	var ios := _call({"is_ios": true})
	var no_app := _call({"is_android": true, "app_present": false})
	var no_bits := _call({"os_arch_bits": null})
	proof["gl_and_android_legs"] = no_graphics.get("gl_evaluated") == false and not str(no_graphics.get("report")).contains("GL Version") and no_gl.get("gl_evaluated") == true and not str(no_gl.get("report")).contains("GL Version") and str(android.get("report")).contains("Android API level: 34\n") and str(ios.get("report")).contains("Android API level: 34\n") and not str(no_app.get("report")).contains("Android API level") and str(no_bits.get("report")).contains("OS: Linux (amd64)\n")
	var patched := _call({"max_memory": 1073741823, "patches": ["p1", "p2"]})
	var no_state := _call({"state_present": false, "patches": ["p1"]})
	var no_data := _call({"state_data_present": false, "patches": ["p1"]})
	proof["memory_cores_patches"] = str(patched.get("report")).contains("Runtime Available Memory: 1023mb\nCores: 8\n") and str(patched.get("report")).contains("Mods: none (vanilla)\nPatches: \np1\n---\np2\n\n\njava.lang") and patched.get("patches_evaluated") == true and no_state.get("patches_evaluated") == false and not str(no_state.get("report")).contains("Patches:") and no_data.get("patches_evaluated") == false and vanilla.get("patches_evaluated") == true and not str(vanilla.get("report")).contains("Patches:")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CRASH_HANDLER_CREATE_REPORT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
