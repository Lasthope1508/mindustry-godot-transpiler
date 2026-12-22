extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	proof["zero_total"] = state.source_payload_seq_total_state(0).get("total") == 0
	proof["positive_total"] = state.source_payload_seq_total_state(7).get("total") == 7
	proof["negative_total"] = state.source_payload_seq_total_state(-3).get("total") == -3
	proof["int_max"] = state.source_payload_seq_total_state(2147483647).get("total") == 2147483647
	proof["int_min"] = state.source_payload_seq_total_state(-2147483648).get("total") == -2147483648
	proof["bool_not_int"] = typeof(state.source_payload_seq_total_state(1).get("total")) == TYPE_INT
	proof["repeat_call_same"] = state.source_payload_seq_total_state(5) == state.source_payload_seq_total_state(5)
	var inp := 9
	state.source_payload_seq_total_state(inp)
	proof["input_unchanged"] = inp == 9
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PAYLOAD_SEQ_TOTAL_PROOF " + JSON.stringify(proof))
	get_tree().quit()
