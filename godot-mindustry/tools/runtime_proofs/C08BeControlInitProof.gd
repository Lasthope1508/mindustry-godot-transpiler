extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := state.source_be_control_init_state(false, true, false, true, false, true, "/tmp/dest.jar", false, "/game/client.jar", ["/game/a.txt", "/game/client.jar", "/game/b.txt"], "", null, -1, null, [], null)
	proof["inactive_no_timer_becopy_still_runs"] = r1.get("timer_scheduled") == false and r1.get("timer_delay") == null and r1.get("fire_condition_met") == null and r1.get("fire_check_update_called") == false and r1.get("deleted_files") == ["/game/a.txt", "/game/b.txt"] and r1.get("copy_done") == true and r1.get("ops") == [["delete", "/game/a.txt"], ["delete", "/game/b.txt"], ["copy_to", "/game/client.jar", "/tmp/dest.jar"]]
	var r2 := state.source_be_control_init_state(true, true, false, true, false, false, null, false, null, [], "", null, -1, null, [], null)
	var r2b := state.source_be_control_init_state(true, false, true, true, false, false, null, false, null, [], "", null, -1, null, [], null)
	var r2c := state.source_be_control_init_state(true, true, false, true, true, false, null, false, null, [], "", null, -1, null, [], null)
	var r2d := state.source_be_control_init_state(true, true, false, false, false, false, null, false, null, [], "", null, -1, null, [], null)
	var r2e := state.source_be_control_init_state(true, false, false, true, false, false, null, false, null, [], "", null, -1, null, [], null)
	proof["active_schedules_60_60_fire_condition"] = r2.get("timer_scheduled") == true and r2.get("timer_delay") == 60 and r2.get("timer_interval") == 60 and r2.get("fire_condition_met") == true and r2.get("fire_check_update_called") == true and r2.get("fire_done_callback") == "noop" and r2.get("ops") == [["timer_schedule", 60, 60]] and r2b.get("fire_check_update_called") == true and r2c.get("fire_condition_met") == false and r2c.get("fire_check_update_called") == false and r2c.get("fire_done_callback") == null and r2d.get("fire_check_update_called") == false and r2e.get("fire_check_update_called") == false
	var r3 := state.source_be_control_init_state(true, true, false, true, false, false, "/x.jar", false, "/game/client.jar", ["/game/a.txt"], "", null, -1, null, [], null)
	proof["becopy_absent_no_file_ops"] = r3.get("ops") == [["timer_schedule", 60, 60]] and r3.get("delete_attempted") == [] and r3.get("remaining_files") == ["/game/a.txt"] and r3.get("copy_attempted") == false and r3.get("copy_target") == null and r3.get("swallowed_error") == null and r3.get("print_stack_trace") == false
	var r4 := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/new.jar", false, "/g/client.jar", ["/g/z.txt", "/g/client.jar", "/g/a.txt", "/g/sub/deep.txt"], "", null, -1, null, [], null)
	proof["delete_filter_excludes_self_order"] = r4.get("delete_attempted") == ["/g/z.txt", "/g/a.txt", "/g/sub/deep.txt"] and r4.get("deleted_files") == ["/g/z.txt", "/g/a.txt", "/g/sub/deep.txt"] and r4.get("remaining_files") == ["/g/client.jar"] and r4.get("copy_target") == "/tmp/new.jar" and r4.get("copy_done") == true
	var r5 := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/out/", true, "/g/client-be.jar", ["/g/client-be.jar"], "", null, -1, null, [], null)
	var r5b := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/out", true, "/g/client-be.jar", ["/g/client-be.jar"], "", null, -1, null, [], null)
	proof["dest_directory_copy_child_target"] = r5.get("copy_target") == "/tmp/out/client-be.jar" and r5b.get("copy_target") == "/tmp/out/client-be.jar" and r5.get("deleted_files") == [] and r5.get("copy_done") == true
	var r6 := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/dest.jar", false, "/g/client.jar", ["/g/a.txt", "/g/client.jar", "/g/b.txt"], "self", "URISyntaxException", -1, null, [], null)
	var r6b := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/dest.jar", false, "/g/client.jar", ["/g/a.txt", "/g/client.jar"], "find_all", "ArcRuntimeException", -1, null, [], null)
	proof["setup_error_no_deletes_swallowed"] = r6.get("delete_attempted") == [] and r6.get("remaining_files") == ["/g/a.txt", "/g/client.jar", "/g/b.txt"] and r6.get("copy_attempted") == false and r6.get("swallowed_error") == "URISyntaxException" and r6.get("print_stack_trace") == true and r6.get("ops") == [["becopy_setup_throw", "self", "URISyntaxException"]] and r6b.get("delete_attempted") == [] and r6b.get("copy_attempted") == false and r6b.get("swallowed_error") == "ArcRuntimeException"
	var r7 := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/dest.jar", false, "/g/client.jar", ["/g/a.txt", "/g/client.jar", "/g/b.txt", "/g/c.txt"], "", null, 1, "ArcRuntimeException", [], null)
	proof["delete_throw_partial_no_copy"] = r7.get("delete_attempted") == ["/g/a.txt", "/g/b.txt"] and r7.get("deleted_files") == ["/g/a.txt"] and r7.get("remaining_files") == ["/g/client.jar", "/g/b.txt", "/g/c.txt"] and r7.get("copy_attempted") == false and r7.get("copy_done") == false and r7.get("swallowed_error") == "ArcRuntimeException" and r7.get("print_stack_trace") == true
	var r8 := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/dest.jar", false, "/g/client.jar", ["/g/a.txt", "/g/client.jar", "/g/b.txt"], "", null, -1, null, [0], null)
	var r8b := state.source_be_control_init_state(false, false, false, true, false, true, "/tmp/dest.jar", false, "/g/client.jar", ["/g/a.txt", "/g/client.jar", "/g/b.txt"], "", null, -1, null, [], "IOException")
	proof["delete_false_ignored_copy_error_swallowed"] = r8.get("delete_attempted") == ["/g/a.txt", "/g/b.txt"] and r8.get("deleted_files") == ["/g/b.txt"] and r8.get("remaining_files") == ["/g/a.txt", "/g/client.jar"] and r8.get("copy_done") == true and r8.get("swallowed_error") == null and r8b.get("copy_attempted") == true and r8b.get("copy_done") == false and r8b.get("deleted_files") == ["/g/a.txt", "/g/b.txt"] and r8b.get("swallowed_error") == "IOException" and r8b.get("print_stack_trace") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BE_CONTROL_INIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
