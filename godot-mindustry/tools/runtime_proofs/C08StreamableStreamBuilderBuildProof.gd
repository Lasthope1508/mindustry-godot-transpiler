extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var buf := PackedByteArray([9, 8, 7])
	var built := state.source_streamable_stream_builder_build_state(4, buf, "packet4", 3, 3)
	proof["new_packet_by_type"] = built.get("ops")[0] == ["new_packet", 4] and built.get("packet") == "packet4"
	proof["stream_from_buffer"] = built.get("stream") == buf and built.get("ops")[1] == ["attach_stream", buf]
	var early := state.source_streamable_stream_builder_build_state(4, buf, "p", 1, 100)
	proof["build_before_done_allowed"] = early.get("packet") == "p" and early.get("stream") == buf
	proof["buffer_not_cleared"] = built.get("buffer") == buf and early.get("buffer") == buf
	var again := state.source_streamable_stream_builder_build_state(4, buf, "packet4b", 3, 3)
	proof["second_build_independent"] = again.get("packet") == "packet4b" and again.get("stream") == buf and built.get("packet") == "packet4"
	proof["received_total_untouched"] = built.get("received") == 3 and built.get("total") == 3 and early.get("received") == 1 and early.get("total") == 100
	var neg := state.source_streamable_stream_builder_build_state(-1, buf, "neg", 0, 0)
	proof["negative_type_verbatim"] = neg.get("ops")[0] == ["new_packet", -1]
	var empty := state.source_streamable_stream_builder_build_state(2, PackedByteArray(), "e", 0, 5)
	proof["empty_buffer_builds"] = empty.get("stream") == PackedByteArray() and empty.get("packet") == "e"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_STREAM_BUILDER_BUILD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
