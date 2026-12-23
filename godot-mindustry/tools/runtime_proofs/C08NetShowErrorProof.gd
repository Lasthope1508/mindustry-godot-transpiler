extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _node(cls: String, msg: Variant, inst: Array, cause: Variant = null, stack: Array = []) -> Dictionary:
	return {"class_name": cls, "message": msg, "instanceof": inst, "stack_trace": stack, "cause": cause}


func _show(over: Dictionary) -> Dictionary:
	var d := {"headless": false, "exception": _node("java.io.IOException", "boom", ["java.io.IOException", "java.lang.Exception"]), "bundle_texts": {"error.io": "IO error", "error.mismatch": "Mismatch", "error.invalidaddress": "Invalid address", "error.unreachable": "Unreachable", "error.timedout": "Timed out", "error.alreadyconnected": "Already connected", "error.any": "Any error", "connectfail": "Connection failed: {0}"}, "client": true}
	d.merge(over, true)
	return state.source_net_show_error_state(d["headless"], d["exception"], d["bundle_texts"], d["client"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _show({"headless": true})
	var r1b := _show({"headless": true, "exception": null})
	proof["headless_only_log_err"] = r1.get("branch") == "headless" and r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "log_err" and r1.get("log_err") == true and r1.get("shown") == null and r1.get("loadfrag_hidden") == false and r1.get("disconnected") == false and r1.get("error") == null and r1.get("thrown_error") == null and r1b.get("log_err") == true and r1b.get("thrown_error") == null and r1b.get("ops").size() == 1
	var r2 := _show({"exception": null})
	proof["null_nonheadless_npe_no_log"] = r2.get("thrown_error") == "NullPointerException" and r2.get("ops") == [] and r2.get("log_err") == false and r2.get("shown") == null and r2.get("loadfrag_hidden") == false and r2.get("disconnected") == false and r2.get("is_error") == false
	var r3 := _show({"exception": _node("java.nio.BufferUnderflowException", "mismatch", ["java.nio.BufferUnderflowException", "java.lang.RuntimeException"])})
	var r3b := _show({"exception": _node("java.nio.BufferOverflowException", "x", ["java.nio.BufferOverflowException", "java.lang.RuntimeException"])})
	var r3c := _show({"exception": _node("java.io.IOException", "wrap", ["java.io.IOException"], _node("java.io.EOFException", "eof", ["java.io.EOFException", "java.io.IOException"]))})
	var r3d := _show({"exception": _node("java.io.IOException", null, ["java.io.IOException"], _node("java.lang.RuntimeException", null, ["java.lang.RuntimeException"], _node("java.io.EOFException", null, ["java.io.EOFException", "java.io.IOException"])))})
	proof["io_buffer_and_direct_eof_cause"] = r3.get("branch") == "io" and r3.get("error_key") == "error.io" and r3.get("error") == "IO error" and r3.get("is_error") == false and r3.get("shown") == "text" and r3.get("show_text_body") == "Connection failed: IO error" and r3.get("ops").slice(0, 5) == [["bundle_get", "error.io"], ["bundle_format", "connectfail", "IO error"], ["show_text", "", "Connection failed: IO error"], ["loadfrag_hide"], ["disconnect_quietly"]] and r3.get("ops").size() == 6 and r3.get("ops")[5][0] == "log_err" and r3b.get("branch") == "io" and r3c.get("branch") == "io" and r3d.get("branch") == "none" and r3d.get("base_error") == null and r3d.get("error") == "" and r3d.get("type") == "class java.io.eofexception" and r3d.get("shown") == "text"
	var r4 := _show({"exception": _node("java.io.IOException", "Mismatch", ["java.io.IOException"])})
	var r4b := _show({"exception": _node("net.jpountz.lz4.LZ4Exception", "corrupt", ["net.jpountz.lz4.LZ4Exception", "java.lang.RuntimeException"])})
	var r4c := _show({"exception": _node("java.lang.IndexOutOfBoundsException", "index", ["java.lang.IndexOutOfBoundsException", "java.lang.RuntimeException"], null, [["java.nio.Buffer", "get", 10]])})
	var r4d := _show({"exception": _node("java.lang.IndexOutOfBoundsException", "index boom", ["java.lang.IndexOutOfBoundsException", "java.lang.RuntimeException"])})
	var r4e := _show({"exception": _node("java.lang.ArrayIndexOutOfBoundsException", null, ["java.lang.ArrayIndexOutOfBoundsException", "java.lang.IndexOutOfBoundsException"], null, [["java.util.ArrayList", "get", 1]])})
	proof["mismatch_equals_lz4_ioobe_stack"] = r4.get("branch") == "mismatch" and r4.get("initial_error") == "mismatch" and r4.get("error") == "Mismatch" and r4.get("stack_trace_checked") == false and r4.get("neat_error_evaluated") == false and r4b.get("branch") == "mismatch" and r4c.get("branch") == "mismatch" and r4c.get("stack_trace_checked") == true and r4d.get("branch") == "any" and r4d.get("is_error") == true and r4d.get("shown") == "exception" and r4e.get("branch") == "none" and r4e.get("stack_trace_checked") == true and r4e.get("error") == ""
	var r5 := _show({"exception": _node("java.lang.IllegalArgumentException", "Port out of range: 99999", ["java.lang.IllegalArgumentException"])})
	var r5b := _show({"exception": _node("java.net.BindException", "Invalid address specified", ["java.net.BindException", "java.io.IOException"])})
	var r5c := _show({"exception": _node("java.io.IOException", "connect failed", ["java.io.IOException"], _node("java.net.BindException", "Cannot assign requested address associated with hostname", ["java.net.BindException", "java.io.IOException"]))})
	var r5d := _show({"exception": _node("java.io.IOException", "address associated", ["java.io.IOException"])})
	proof["invalidaddress_legs_and_neat_error"] = r5.get("branch") == "invalidaddress" and r5.get("error") == "Invalid address" and r5.get("neat_error_evaluated") == false and r5.get("neat_error") == null and r5b.get("branch") == "invalidaddress" and r5b.get("neat_error_evaluated") == false and r5c.get("branch") == "invalidaddress" and r5c.get("neat_error_evaluated") == true and r5c.get("neat_error").contains("> IO: 'connect failed'") and r5c.get("neat_error").contains("> Bind: 'Cannot assign requested address associated with hostname'") and r5d.get("branch") == "invalidaddress" and r5d.get("neat_error_evaluated") == true
	var r6 := _show({"exception": _node("java.net.ConnectException", "CONNECTION REFUSED", ["java.net.ConnectException", "java.io.IOException"])})
	var r6b := _show({"exception": _node("java.io.IOException", null, ["java.io.IOException"], _node("java.net.UnknownHostException", null, ["java.net.UnknownHostException", "java.io.IOException"]))})
	var r6c := _show({"exception": _node("java.io.IOException", "alreadyconnected", ["java.io.IOException"], _node("java.net.SocketTimeoutException", null, ["java.net.SocketTimeoutException", "java.io.IOException"]))})
	var r6d := _show({"exception": _node("java.io.IOException", "alreadyconnected", ["java.io.IOException"])})
	var r6e := _show({"exception": _node("java.io.IOException", "Connection is closed", ["java.io.IOException"])})
	var r6f := _show({"exception": _node("java.io.IOException", "connection refused", ["java.io.IOException"], _node("java.net.SocketTimeoutException", null, ["java.net.SocketTimeoutException", "java.io.IOException"]))})
	proof["unreachable_timedout_alreadyconnected_order"] = r6.get("branch") == "unreachable" and r6.get("error") == "Unreachable" and r6b.get("branch") == "unreachable" and r6b.get("base_error") == null and r6b.get("initial_error") == "" and r6b.get("type") == "class java.net.unknownhostexception" and r6b.get("deepest_class_name") == "java.net.UnknownHostException" and r6c.get("branch") == "timedout" and r6c.get("error") == "Timed out" and r6d.get("branch") == "alreadyconnected" and r6e.get("branch") == "alreadyconnected" and r6f.get("branch") == "unreachable" and r6f.get("base_error") == "connection refused"
	var r7 := _show({"exception": _node("java.io.IOException", "First", ["java.io.IOException"], _node("java.lang.RuntimeException", null, ["java.lang.RuntimeException"], _node("java.lang.IllegalStateException", "Boom Failure", ["java.lang.IllegalStateException"])))})
	var r7b := _show({"exception": _node("java.io.IOException", "first", ["java.io.IOException"], _node("java.lang.RuntimeException", "Middle Msg", ["java.lang.RuntimeException"], _node("java.lang.IllegalStateException", null, ["java.lang.IllegalStateException"])))})
	var r7c := _show({"client": false})
	proof["any_is_error_show_exception_and_final_message_chain"] = r7.get("base_error") == "Boom Failure" and r7.get("initial_error") == "boom failure" and r7.get("branch") == "any" and r7.get("error_key") == "error.any" and r7.get("error") == "Any error" and r7.get("is_error") == true and r7.get("shown") == "exception" and r7.get("show_exception_title") == "@error.any" and r7.get("show_text_body") == null and r7.get("loadfrag_hidden") == true and r7.get("disconnected") == true and r7.get("log_err") == true and r7.get("ops").has(["show_exception", "@error.any", r7.get("ops")[1][2]]) and not r7.get("ops").has(["bundle_format", "connectfail", "Any error"]) and r7b.get("base_error") == "Middle Msg" and r7b.get("branch") == "any" and r7c.get("branch") == "any" and r7c.get("disconnected") == false and not r7c.get("ops").has(["disconnect_quietly"])
	var r8 := _show({"exception": _node("java.io.IOException", null, ["java.io.IOException"]), "client": false})
	var r8b := _show({"exception": _node("java.io.IOException", null, ["java.io.IOException"]), "bundle_texts": {}})
	var r8c := _show({"exception": _node("java.nio.BufferUnderflowException", "x", ["java.nio.BufferUnderflowException"]), "bundle_texts": {}})
	var r8d := _show({"exception": _node("java.lang.IllegalArgumentException", "port out of range", ["java.lang.IllegalArgumentException"]), "bundle_texts": {"error.invalidaddress": "Bad address", "connectfail": "Failed!"}})
	var r8e := _show({"exception": _node("java.io.IOException", null, ["java.io.IOException"]), "bundle_texts": {"connectfail": "{{0}}: {0}"}})
	proof["empty_error_connectfail_format_and_client_disconnect"] = r8.get("base_error") == null and r8.get("initial_error") == "" and r8.get("branch") == "none" and r8.get("error_key") == null and r8.get("error") == "" and r8.get("is_error") == false and r8.get("shown") == "text" and r8.get("show_text_title") == "" and r8.get("show_text_body") == "Connection failed: " and r8.get("loadfrag_hidden") == true and r8.get("disconnected") == false and r8.get("log_err") == true and r8b.get("show_text_body") == "???connectfail???" and r8c.get("branch") == "io" and r8c.get("error") == "???error.io???" and r8c.get("show_text_body") == "???connectfail???" and r8d.get("branch") == "invalidaddress" and r8d.get("error") == "Bad address" and r8d.get("show_text_body") == "Failed!" and r8e.get("show_text_body") == "{0}}: "
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NET_SHOW_ERROR_PROOF " + JSON.stringify(proof))
	get_tree().quit()
