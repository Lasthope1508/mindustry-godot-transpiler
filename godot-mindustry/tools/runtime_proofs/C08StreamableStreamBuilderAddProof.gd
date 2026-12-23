extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var bytes := PackedByteArray([1, 2, 3])
	var plain := state.source_streamable_stream_builder_add_state(10, bytes, null, false)
	proof["received_incremented_first"] = plain.get("received") == 13 and plain.get("ops")[0] == ["add_received", 13]
	proof["nonincremental_stream_write"] = plain.get("ops")[1] == ["stream_write", bytes]
	var inc := state.source_streamable_stream_builder_add_state(0, bytes, "inc", false)
	proof["incremental_delegates_add"] = inc.get("ops")[1] == ["incremental_add", bytes] and inc.get("received") == 3
	var failed := state.source_streamable_stream_builder_add_state(10, bytes, null, true)
	proof["io_error_wrapped_runtime"] = failed.get("error") == "RuntimeException: IOException"
	proof["received_kept_on_error"] = failed.get("received") == 13 and failed.get("ops").size() == 2
	var empty := state.source_streamable_stream_builder_add_state(5, PackedByteArray(), null, false)
	proof["empty_bytes_still_writes"] = empty.get("received") == 5 and empty.get("ops")[1][0] == "stream_write"
	proof["ops_order_pinned"] = plain.get("ops").size() == 2 and plain.get("ops")[0][0] == "add_received" and plain.get("ops")[1][0] == "stream_write"
	proof["error_null_on_success"] = plain.get("error") == null and inc.get("error") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_STREAM_BUILDER_ADD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
