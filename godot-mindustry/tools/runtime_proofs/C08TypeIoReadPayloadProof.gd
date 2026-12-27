extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"read_stream": "reads_token", "payload_read_result": "payload_token", "payload_read_throws": false}
	d.merge(over, true)
	return state.source_type_io_read_payload_state(d["read_stream"], d["payload_read_result"], d["payload_read_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["returns_callee_result_verbatim"] = r1.get("result") == "payload_token" and r1.get("thrown_error") == null
	var r2 := _run({"payload_read_result": null})
	proof["null_result_returned"] = r2.get("result") == null and r2.get("thrown_error") == null
	var r3 := _run({"read_stream": null})
	proof["null_read_forwarded_no_validation"] = r3.get("ops") == [["payload_read", null]] and r3.get("result") == "payload_token"
	var r4 := _run({"payload_read_throws": true})
	proof["callee_throw_propagates_no_result"] = r4.get("thrown_error") == "callee_throw" and r4.get("thrown_stage") == "payload_read" and r4.get("result") == null and r4.get("ops") == [["payload_read", "reads_token"]]
	var r5 := _run({"payload_read_result": {"kind": "payload", "id": 3}})
	proof["result_token_verbatim"] = r5.get("result") == {"kind": "payload", "id": 3}
	proof["ops_record_single_read_call"] = r1.get("ops") == [["payload_read", "reads_token"]]
	proof["no_throw_error_null"] = r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	proof["distinct_results_not_cached"] = _run({"payload_read_result": "a"}).get("result") == "a" and _run({"payload_read_result": "b"}).get("result") == "b"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TYPE_IO_READ_PAYLOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
