extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_crash_handler_log_state("/data", 1700000000000, "REPORT", "")
	proof["success_write_path_and_report"] = ok.get("ops") == [["write_string", "/data/crashes/crash_1700000000000.txt", "REPORT"]] and ok.get("path") == "/data/crashes/crash_1700000000000.txt" and ok.get("report_evaluated") == true and ok.get("swallowed") == false
	var no_dir := state.source_crash_handler_log_state("/data", 5, "REPORT", "data_directory")
	proof["data_directory_failure_swallowed"] = no_dir.get("ops") == [] and no_dir.get("path") == null and no_dir.get("report_evaluated") == false and no_dir.get("swallowed") == true
	var no_report := state.source_crash_handler_log_state("/data", 5, "REPORT", "create_report")
	proof["create_report_failure_swallowed"] = no_report.get("ops") == [] and no_report.get("path") == "/data/crashes/crash_5.txt" and no_report.get("report_evaluated") == true and no_report.get("swallowed") == true
	var no_write := state.source_crash_handler_log_state("/data", 5, "REPORT", "write_string")
	proof["write_failure_swallowed"] = no_write.get("ops") == [] and no_write.get("path") == "/data/crashes/crash_5.txt" and no_write.get("swallowed") == true
	var millis := state.source_crash_handler_log_state("/data", 0, "R", "")
	proof["millis_in_filename"] = millis.get("path") == "/data/crashes/crash_0.txt"
	var nested := state.source_crash_handler_log_state("/home/user/.local/share/Mindustry", 42, "R", "")
	proof["crashes_child_path"] = nested.get("path") == "/home/user/.local/share/Mindustry/crashes/crash_42.txt" and nested.get("ops") == [["write_string", "/home/user/.local/share/Mindustry/crashes/crash_42.txt", "R"]]
	var empty := state.source_crash_handler_log_state("/data", 7, "", "")
	proof["empty_report_written"] = empty.get("ops") == [["write_string", "/data/crashes/crash_7.txt", ""]] and empty.get("swallowed") == false
	proof["no_throw_any_leg"] = [ok, no_dir, no_report, no_write].all(func(r): return r.get("ops") is Array and r.has("swallowed"))
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CRASH_HANDLER_LOG_PROOF " + JSON.stringify(proof))
	get_tree().quit()
