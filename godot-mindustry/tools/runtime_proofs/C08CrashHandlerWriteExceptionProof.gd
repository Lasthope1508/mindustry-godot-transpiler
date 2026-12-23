extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ok := state.source_crash_handler_write_exception_state(true, "java.lang.RuntimeException: boom\n\tat a.B(C.java:1)\n")
	proof["text_passthrough"] = ok.get("text") == "java.lang.RuntimeException: boom\n\tat a.B(C.java:1)\n" and ok.get("threw") == false
	proof["ops_no_close_flush"] = ok.get("ops") == [["string_writer"], ["print_writer"], ["print_stack_trace"]]
	var null_e := state.source_crash_handler_write_exception_state(false, "ignored")
	proof["null_exception_throws"] = null_e.get("text") == null and null_e.get("threw") == true and null_e.get("ops") == [["string_writer"], ["print_writer"], ["print_stack_trace"]]
	var empty := state.source_crash_handler_write_exception_state(true, "")
	proof["empty_text"] = empty.get("text") == "" and empty.get("threw") == false
	var multi := state.source_crash_handler_write_exception_state(true, "line1\nline2\nCaused by: x\n")
	proof["multiline_text_preserved"] = multi.get("text") == "line1\nline2\nCaused by: x\n"
	proof["writer_before_print_order"] = ok.get("ops")[0] == ["string_writer"] and ok.get("ops")[1] == ["print_writer"] and ok.get("ops")[2] == ["print_stack_trace"]
	var unicode := state.source_crash_handler_write_exception_state(true, "tab\téchec ☃")
	proof["unicode_text_preserved"] = unicode.get("text") == "tab\téchec ☃"
	proof["null_ops_exact"] = null_e.get("ops").size() == 3 and not null_e.get("ops").has(["close"]) and not null_e.get("ops").has(["flush"])
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CRASH_HANDLER_WRITE_EXCEPTION_PROOF " + JSON.stringify(proof))
	get_tree().quit()
