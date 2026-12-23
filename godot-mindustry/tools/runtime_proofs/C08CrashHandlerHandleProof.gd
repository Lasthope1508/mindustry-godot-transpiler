extends Node

const state := preload("res://src/game/SourceNetState.gd")

const PATH := "/appdata/crashes/crash-report-12_24_2026_03_00_00.txt"


func _base() -> Dictionary:
	return {"log_err_throws": false, "manual_save_throws": false, "username": "player", "version_modifier": "", "version_type": "official", "version_number": 146, "version_build": 146, "version_revision": 0, "version_properties": null, "properties_load_throws": false, "app_data_directory": "/appdata", "app_name": "Mindustry", "date_string": "12_24_2026_03_00_00", "report": "REPORT", "write_failure_stage": "", "net_dispose_throws": false}


func _call(overrides: Dictionary) -> Dictionary:
	var d := _base()
	d.merge(overrides, true)
	return state.source_crash_handler_handle_state(d["log_err_throws"], d["manual_save_throws"], d["username"], d["version_modifier"], d["version_type"], d["version_number"], d["version_build"], d["version_revision"], d["version_properties"], d["properties_load_throws"], d["app_data_directory"], d["app_name"], d["date_string"], d["report"], d["write_failure_stage"], d["net_dispose_throws"])


func _has(ops: Array, op: Array) -> bool:
	for entry in ops:
		if entry == op:
			return true
	return false


func _ready() -> void:
	var proof: Dictionary = {}
	var anuke := _call({"username": "anuke"})
	var anuke_null_mod := _call({"username": "anuke", "version_modifier": null, "version_number": 0})
	proof["anuke_early_exit"] = anuke.get("ops") == [["log_err_exception"], ["manual_save"], ["exit", 1]] and anuke.get("exited_early") == true and anuke.get("report_path") == null and anuke_null_mod.get("exited_early") == true and not _has(anuke_null_mod.get("ops"), ["load_version_properties", "/version.properties"])
	var steam := _call({"username": "anuke", "version_modifier": "steam"})
	proof["anuke_steam_modifier_continues"] = steam.get("ops") == [["log_err_exception"], ["manual_save"], ["mkdirs", "/appdata/crashes"], ["write_string", PATH, "REPORT"], ["write_listener", PATH], ["net_dispose"], ["exit", 1]] and steam.get("exited_early") == false and steam.get("report_path") == PATH and steam.get("version_number") == 146
	var death := _call({"username": null, "version_number": 0})
	proof["username_null_death_exit"] = death.get("ops") == [["log_err_exception"], ["manual_save"], ["print_stack_trace", "death"], ["exit", 1]] and death.get("version_number") == 0 and death.get("report_path") == null and death.get("exited_early") == false
	var dot := _call({"version_number": 0, "version_properties": {"type": "be", "number": "150", "modifier": "steam", "build": "12.3"}})
	proof["version_load_dot_build"] = dot.get("version_type") == "be" and dot.get("version_number") == 150 and dot.get("version_modifier") == "steam" and dot.get("version_build") == 12 and dot.get("version_revision") == 3 and _has(dot.get("ops"), ["load_version_properties", "/version.properties"]) and not _has(dot.get("ops"), ["log_err", "Failed to parse version."])
	var plain := _call({"version_number": 0, "version_properties": {"type": "official", "number": "150", "modifier": "", "build": "42"}})
	var unparseable := _call({"version_number": 0, "version_properties": {"type": "official", "number": "150", "modifier": "", "build": "abc"}})
	var min_int := _call({"version_number": 0, "version_properties": {"type": "official", "number": "150", "modifier": "", "build": "-2147483648"}})
	var plus := _call({"version_number": 0, "version_properties": {"type": "official", "number": "150", "modifier": "", "build": "+7"}})
	proof["version_load_plain_and_unparseable_build"] = plain.get("version_build") == 42 and unparseable.get("version_build") == -1 and min_int.get("version_build") == -1 and plus.get("version_build") == 7 and plain.get("version_revision") == 0
	var bad_number := _call({"version_number": 0, "version_properties": {"type": "be", "number": "x", "modifier": "steam", "build": "9.9"}})
	var bad_revision := _call({"version_number": 0, "version_properties": {"type": "be", "number": "150", "modifier": "steam", "build": "1.x"}})
	var missing_build := _call({"version_number": 0, "version_properties": {"type": "be", "number": "150", "modifier": "steam"}})
	var missing_resource := _call({"version_number": 0})
	var load_throws := _call({"version_number": 0, "version_properties": {"type": "be", "number": "150", "modifier": "steam", "build": "9.9"}, "properties_load_throws": true})
	proof["version_parse_error_keeps_partial"] = bad_number.get("version_type") == "be" and bad_number.get("version_number") == 0 and bad_number.get("version_modifier") == "" and bad_number.get("version_build") == 146 and _has(bad_number.get("ops"), ["print_stack_trace", "parse_error"]) and _has(bad_number.get("ops"), ["log_err", "Failed to parse version."]) and bad_revision.get("version_build") == 1 and bad_revision.get("version_revision") == 0 and bad_revision.get("version_modifier") == "steam" and missing_build.get("version_build") == 146 and missing_build.get("version_number") == 150 and missing_resource.get("version_type") == "official" and _has(missing_resource.get("ops"), ["log_err", "Failed to parse version."]) and load_throws.get("version_number") == 0 and load_throws.get("version_type") == "official"
	var normal := _call({})
	proof["report_write_listener_and_dispose_order"] = normal.get("ops") == [["log_err_exception"], ["manual_save"], ["mkdirs", "/appdata/crashes"], ["write_string", PATH, "REPORT"], ["write_listener", PATH], ["net_dispose"], ["exit", 1]]
	var no_report := _call({"write_failure_stage": "create_report"})
	var no_write := _call({"write_failure_stage": "write_string"})
	var listener_throws := _call({"write_failure_stage": "write_listener"})
	var dispose_throws := _call({"net_dispose_throws": true})
	var inner_throws := _call({"log_err_throws": true, "manual_save_throws": true})
	proof["save_failure_legs"] = _has(no_report.get("ops"), ["mkdirs", "/appdata/crashes"]) and not _has(no_report.get("ops"), ["write_string", PATH, "REPORT"]) and _has(no_report.get("ops"), ["log_err", "Failed to save local crash report."]) and _has(no_write.get("ops"), ["write_string", PATH, "REPORT"]) and not _has(no_write.get("ops"), ["write_listener", PATH]) and _has(no_write.get("ops"), ["log_err", "Failed to save local crash report."]) and _has(listener_throws.get("ops"), ["write_listener", PATH]) and _has(listener_throws.get("ops"), ["log_err", "Failed to save local crash report."]) and dispose_throws.get("ops").slice(-3) == [["net_dispose"], ["net_dispose_error_swallowed"], ["exit", 1]] and inner_throws.get("ops").slice(0, 4) == [["log_err_exception"], ["print_stack_trace", "exception"], ["manual_save"], ["manual_save_error_swallowed"]] and no_report.get("ops")[-1] == ["exit", 1]
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CRASH_HANDLER_HANDLE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
