extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var none := state.source_streamable_stream_builder_close_state(null)
	proof["null_no_ops"] = none.get("ops") == []
	proof["null_not_closed"] = none.get("closed") == false
	var present := state.source_streamable_stream_builder_close_state("inc")
	proof["present_close_op"] = present.get("ops") == [["incremental_close"]]
	proof["present_closed"] = present.get("closed") == true
	proof["string_token_closes"] = state.source_streamable_stream_builder_close_state("x").get("closed") == true
	proof["dict_token_closes"] = state.source_streamable_stream_builder_close_state({}).get("closed") == true
	proof["false_token_closes"] = state.source_streamable_stream_builder_close_state(false).get("closed") == true
	proof["deterministic_repeat"] = state.source_streamable_stream_builder_close_state(null) == none and state.source_streamable_stream_builder_close_state("inc") == present
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_STREAMABLE_STREAM_BUILDER_CLOSE_PROOF " + JSON.stringify(proof))
	get_tree().quit()
