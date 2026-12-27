extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"writes": "writes_token", "payload": "payload_token", "payload_write_throws": false}
	d.merge(over, true)
	return state.source_type_io_write_payload_state(d["writes"], d["payload"], d["payload_write_throws"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["forwards_payload_first_arg_order"] = r1.get("ops") == [["payload_write", "payload_token", "writes_token"]] and r1.get("arg_order") == ["payload", "writes"]
	var r2 := _run({"payload": null})
	proof["null_payload_forwarded_no_validation"] = r2.get("ops") == [["payload_write", null, "writes_token"]] and r2.get("thrown_error") == null
	var r3 := _run({"writes": null})
	proof["null_writes_forwarded_no_validation"] = r3.get("ops") == [["payload_write", "payload_token", null]] and r3.get("thrown_error") == null
	var r4 := _run({"writes": null, "payload": null})
	proof["both_null_forwarded"] = r4.get("ops") == [["payload_write", null, null]] and r4.get("forwarded_payload") == null and r4.get("forwarded_writes") == null
	var r5 := _run({"payload_write_throws": true})
	proof["callee_throw_propagates_after_call"] = r5.get("thrown_error") == "callee_throw" and r5.get("thrown_stage") == "payload_write" and r5.get("ops") == [["payload_write", "payload_token", "writes_token"]]
	var r6 := _run({"writes": {"kind": "writes"}, "payload": {"kind": "payload", "id": 7}})
	proof["tokens_forwarded_verbatim"] = r6.get("forwarded_payload") == {"kind": "payload", "id": 7} and r6.get("forwarded_writes") == {"kind": "writes"}
	proof["no_throw_error_null"] = r1.get("thrown_error") == null and r1.get("thrown_stage") == null
	proof["forwarded_fields_not_swapped"] = r1.get("forwarded_payload") == "payload_token" and r1.get("forwarded_writes") == "writes_token"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_TYPE_IO_WRITE_PAYLOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
