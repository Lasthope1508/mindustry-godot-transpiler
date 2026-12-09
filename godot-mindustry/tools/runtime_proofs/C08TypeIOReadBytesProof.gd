extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readBytes(Reads) (N2652):
	# TypeIO.java:1171-1174:
	# public static byte[] readBytes(Reads read){
	# short length = read.s();
	# return read.b(new byte[length]);
	# }
	# Frame: the GD function receives the
	# already-read short length and the bytes
	# the Reads stream would have produced,
	# already read; Java fills a fresh
	# byte[length] array and returns it, so the
	# GD result is exactly the frame's bytes.

	var bytes: PackedByteArray = PackedByteArray([1, 2, 3])
	var result: Dictionary = state.source_type_io_read_bytes_state(3, bytes)
	proof["bytes_value_is_bytes"] = result.get("bytes") == bytes
	proof["bytes_empty_is_empty"] = state.source_type_io_read_bytes_state(0, PackedByteArray()).get("bytes") == PackedByteArray()
	proof["bytes_is_packed_byte_array"] = typeof(result.get("bytes")) == TYPE_PACKED_BYTE_ARRAY
	proof["bytes_returns_one_key_envelope"] = result.size() == 1 and result.has("bytes")
	proof["bytes_result_has_bytes_key"] = result.has("bytes")
	var again: Dictionary = state.source_type_io_read_bytes_state(3, bytes)
	proof["bytes_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_bytes_state(3, bytes)
	proof["bytes_stateless_across_calls"] = third == result
	proof["bytes_length_matches"] = result.get("bytes").size() == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadBytesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
