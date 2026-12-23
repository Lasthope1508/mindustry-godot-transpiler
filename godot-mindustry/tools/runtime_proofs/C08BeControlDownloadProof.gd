extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _dl(over: Dictionary) -> Dictionary:
	var d := {"furl": "https://example/be.jar", "dest_path": "/data/bebuild/client-be-250.jar", "open_error_stage": "", "open_error": null, "content_length": 4196, "length_present": true, "length_throw_error": null, "read_results": [4096, 100, -1], "read_error_index": -1, "read_error": null, "canceled_present": true, "canceled_values": [false, false, false], "canceled_throw_check_index": -1, "canceled_throw_error": null, "progressor_present": true, "progressor_throw_index": -1, "progressor_throw_error": null, "write_throw_index": -1, "write_throw_error": null, "out_close_error": null, "in_close_error": null, "done_present": true, "done_throw_error": null, "error_present": true, "error_callback_throw_error": null}
	d.merge(over, true)
	return state.source_be_control_download_state(d["furl"], d["dest_path"], d["open_error_stage"], d["open_error"], d["content_length"], d["length_present"], d["length_throw_error"], d["read_results"], d["read_error_index"], d["read_error"], d["canceled_present"], d["canceled_values"], d["canceled_throw_check_index"], d["canceled_throw_error"], d["progressor_present"], d["progressor_throw_index"], d["progressor_throw_error"], d["write_throw_index"], d["write_throw_error"], d["out_close_error"], d["in_close_error"], d["done_present"], d["done_throw_error"], d["error_present"], d["error_callback_throw_error"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _dl({})
	proof["basic_chunks_progress_done_close_order"] = r1.get("submitted") == true and r1.get("size") == 4196 and r1.get("length_value") == 4196 and r1.get("counter") == 4196 and r1.get("written_chunks") == [4096, 100] and r1.get("total_written") == 4196 and r1.get("reads_consumed") == 3 and r1.get("canceled_checks") == 3 and r1.get("progress_values").size() == 2 and r1.get("progress_values")[0] > 0.97 and r1.get("progress_values")[0] < 0.98 and r1.get("progress_values")[1] == 1.0 and r1.get("out_closed") == true and r1.get("in_closed") == true and r1.get("done_called") == true and r1.get("error_called") == false and r1.get("error") == null and r1.get("blocked") == false and r1.get("ops").find(["length_callback", 4196]) < r1.get("ops").find(["read", 4096]) and r1.get("ops").find(["progressor", r1.get("progress_values")[0]]) < r1.get("ops").find(["write", 4096]) and r1.get("ops").find(["out_close"]) < r1.get("ops").find(["in_close"]) and r1.get("ops").find(["in_close"]) < r1.get("ops").find(["done"])
	var r2 := _dl({"canceled_values": [false, true, true]})
	var r2b := _dl({"canceled_values": [false, true, false]})
	var r2c := _dl({"canceled_values": [true, false]})
	proof["cancel_after_read_chunk_dropped"] = r2.get("written_chunks") == [4096] and r2.get("counter") == 4096 and r2.get("total_written") == 4096 and r2.get("reads_consumed") == 2 and r2.get("canceled_checks") == 3 and r2.get("out_closed") == true and r2.get("in_closed") == true and r2.get("done_called") == false and r2.get("error_called") == false and r2.get("error") == null and r2b.get("written_chunks") == [4096] and r2b.get("done_called") == true and r2c.get("written_chunks") == [] and r2c.get("counter") == 0 and r2c.get("reads_consumed") == 1 and r2c.get("canceled_checks") == 2 and r2c.get("done_called") == true
	var r3 := _dl({"content_length": 0, "read_results": [-1], "canceled_values": [false]})
	var r3b := _dl({"content_length": 0, "read_results": [0, -1], "canceled_values": [false, false]})
	var r3c := _dl({"content_length": -1, "read_results": [512, -1], "canceled_values": [false, false]})
	var r3d := _dl({"content_length": 0, "read_results": [100], "canceled_values": [false]})
	var r3e := _dl({"content_length": 100, "read_results": [100, -1], "canceled_values": [false, false]})
	proof["eof_immediate_zero_chunk_negative_size_blocked"] = r3.get("length_value") == 0 and r3.get("progress_values") == [] and r3.get("canceled_checks") == 1 and r3.get("done_called") == true and r3.get("counter") == 0 and r3b.get("written_chunks") == [0] and r3b.get("progress_values").size() == 1 and is_nan(r3b.get("progress_values")[0]) and r3b.get("done_called") == true and r3c.get("length_value") == -1 and r3c.get("progress_values") == [-512.0] and r3c.get("done_called") == true and r3d.get("blocked") == true and r3d.get("written_chunks") == [100] and r3d.get("out_closed") == false and r3d.get("done_called") == false and r3d.get("error_called") == false and r3e.get("progress_values") == [1.0]
	var r4 := _dl({"length_throw_error": "RuntimeException"})
	var r4b := _dl({"length_present": false})
	proof["length_callback_throw_and_null_no_close"] = r4.get("error") == "RuntimeException" and r4.get("error_called") == true and r4.get("reads_consumed") == 0 and r4.get("out_closed") == false and r4.get("in_closed") == false and r4.get("done_called") == false and r4.get("length_value") == 4196 and r4b.get("error") == "NullPointerException" and r4b.get("error_called") == true and r4b.get("reads_consumed") == 0 and r4b.get("out_closed") == false
	var r5 := _dl({"read_error_index": 1, "read_error": "IOException"})
	var r5b := _dl({"progressor_throw_index": 0, "progressor_throw_error": "RuntimeException"})
	var r5c := _dl({"write_throw_index": 0, "write_throw_error": "IOException"})
	var r5d := _dl({"progressor_present": false})
	proof["read_error_progressor_write_throws_no_close"] = r5.get("written_chunks") == [4096] and r5.get("counter") == 4096 and r5.get("error") == "IOException" and r5.get("error_called") == true and r5.get("out_closed") == false and r5.get("done_called") == false and r5b.get("counter") == 4096 and r5b.get("written_chunks") == [] and r5b.get("progress_values").size() == 1 and r5b.get("error") == "RuntimeException" and r5b.get("out_closed") == false and r5c.get("counter") == 4096 and r5c.get("written_chunks") == [] and r5c.get("total_written") == 0 and r5c.get("error") == "IOException" and r5c.get("ops").has(["write", 4096]) and r5d.get("error") == "NullPointerException" and r5d.get("counter") == 4096 and r5d.get("written_chunks") == [] and r5d.get("progress_values") == []
	var r6 := _dl({"open_error_stage": "url", "open_error": "MalformedURLException"})
	var r6b := _dl({"open_error_stage": "cast", "open_error": "ClassCastException"})
	var r6c := _dl({"open_error_stage": "input_stream", "open_error": "IOException"})
	var r6d := _dl({"open_error_stage": "dest_write", "open_error": "IOException"})
	proof["open_stage_throws"] = r6.get("error") == "MalformedURLException" and r6.get("error_called") == true and r6.get("ops") == [["main_executor_submit"], ["new_url", "https://example/be.jar"], ["error_callback", "MalformedURLException"]] and r6.get("reads_consumed") == 0 and r6b.get("error") == "ClassCastException" and not r6b.get("ops").has(["get_input_stream"]) and r6c.get("error") == "IOException" and r6c.get("ops").has(["get_input_stream"]) and not r6c.get("ops").has(["dest_write", "/data/bebuild/client-be-250.jar", false, 4096]) and r6d.get("error") == "IOException" and r6d.get("ops").has(["dest_write", "/data/bebuild/client-be-250.jar", false, 4096]) and r6d.get("in_closed") == false and r6d.get("out_closed") == false and r6d.get("done_called") == false
	var r7 := _dl({"out_close_error": "IOException"})
	var r7b := _dl({"in_close_error": "IOException"})
	proof["close_throws_skip_done"] = r7.get("error") == "IOException" and r7.get("error_called") == true and r7.get("out_closed") == false and r7.get("in_closed") == false and not r7.get("ops").has(["in_close"]) and r7.get("done_called") == false and r7.get("written_chunks") == [4096, 100] and r7b.get("error") == "IOException" and r7b.get("out_closed") == true and r7b.get("in_closed") == false and r7b.get("done_called") == false and r7b.get("error_called") == true
	var r8 := _dl({"done_throw_error": "RuntimeException"})
	var r8b := _dl({"length_throw_error": "IOException", "error_callback_throw_error": "RuntimeException"})
	var r8c := _dl({"canceled_throw_check_index": 0, "canceled_throw_error": "RuntimeException"})
	var r8d := _dl({"canceled_present": false})
	var r8e := _dl({"done_present": false})
	var r8f := _dl({"length_throw_error": "IOException", "error_present": false})
	proof["done_throw_error_after_done_and_callback_throws"] = r8.get("done_called") == true and r8.get("error_called") == true and r8.get("error") == "RuntimeException" and r8.get("ops").find(["done"]) < r8.get("ops").find(["error_callback", "RuntimeException"]) and r8b.get("error") == "IOException" and r8b.get("error_called") == true and r8b.get("error_callback_error") == "RuntimeException" and r8c.get("error") == "RuntimeException" and r8c.get("written_chunks") == [] and r8c.get("counter") == 0 and r8c.get("reads_consumed") == 1 and r8d.get("error") == "NullPointerException" and r8d.get("written_chunks") == [] and r8d.get("reads_consumed") == 1 and r8e.get("error") == "NullPointerException" and r8e.get("done_called") == false and r8e.get("error_called") == true and r8e.get("out_closed") == true and r8f.get("error") == "IOException" and r8f.get("error_called") == false and r8f.get("error_callback_error") == "NullPointerException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_BE_CONTROL_DOWNLOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
