extends Node

const state := preload("res://src/game/SourceNetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var basic := state.source_network_io_write_string_maxlen_state("hello", 100)
	var expected := PackedByteArray([5])
	expected.append_array("hello".to_utf8_buffer())
	proof["basic_length_prefix"] = basic.get("bytes") == expected and basic.get("length") == 5 and basic.get("length_byte") == 5 and basic.get("error") == null
	var trunc := state.source_network_io_write_string_maxlen_state("hello", 3)
	proof["truncation_at_maxlen"] = trunc.get("bytes") == PackedByteArray([3, 104, 101, 108]) and trunc.get("truncated") == true and trunc.get("length") == 3
	var mid := state.source_network_io_write_string_maxlen_state("aé", 2)
	proof["utf8_truncation_mid_char"] = mid.get("bytes") == PackedByteArray([2, 97, 0xc3]) and mid.get("truncated") == true
	var wrap := state.source_network_io_write_string_maxlen_state("a".repeat(200), 200)
	var wrap2 := state.source_network_io_write_string_maxlen_state("a".repeat(260), 300)
	proof["length_byte_wraps_over_127"] = wrap.get("bytes")[0] == 200 and wrap.get("length_byte") == -56 and wrap.get("bytes").size() == 201 and wrap2.get("bytes")[0] == 4 and wrap2.get("length_byte") == 4 and wrap2.get("length") == 260
	var zero := state.source_network_io_write_string_maxlen_state("abc", 0)
	var empty := state.source_network_io_write_string_maxlen_state("", 5)
	proof["maxlen_zero_and_empty"] = zero.get("bytes") == PackedByteArray([0]) and zero.get("truncated") == true and empty.get("bytes") == PackedByteArray([0]) and empty.get("truncated") == false
	var exact := state.source_network_io_write_string_maxlen_state("abc", 3)
	proof["exact_maxlen_not_truncated"] = exact.get("bytes") == PackedByteArray([3, 97, 98, 99]) and exact.get("truncated") == false
	var null_str := state.source_network_io_write_string_maxlen_state(null, 10)
	proof["null_throws_npe"] = null_str.get("error") == "NullPointerException" and null_str.get("bytes").size() == 0
	var neg := state.source_network_io_write_string_maxlen_state("abc", -1)
	var neg_empty := state.source_network_io_write_string_maxlen_state("", -1)
	proof["negative_maxlen_throws"] = neg.get("error") == "IllegalArgumentException" and neg_empty.get("error") == "IllegalArgumentException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_NETWORK_IO_WRITE_STRING_MAXLEN_PROOF " + JSON.stringify(proof))
	get_tree().quit()
