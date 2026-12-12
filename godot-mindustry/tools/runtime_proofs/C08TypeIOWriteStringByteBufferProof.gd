extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeString(ByteBuffer, String) (N2712):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_string_byte_buffer_state(false, "hi")
	var long_text := "a".repeat(40000)
	var long_ops: Array = state.source_type_io_write_string_byte_buffer_state(false, long_text).get("ops")
	proof["type_io_write_string_byte_buffer_case_a"] = state.source_type_io_write_string_byte_buffer_state(true, "").get("ops") == [["s", -1]]
	proof["type_io_write_string_byte_buffer_case_b"] = result.get("ops") == [["s", 2], ["bytes", [104, 105]]] and state.source_type_io_write_string_byte_buffer_state(false, "").get("ops") == [["s", 0], ["bytes", []]]
	proof["type_io_write_string_byte_buffer_case_c"] = state.source_type_io_write_string_byte_buffer_state(false, "\u00e9").get("ops") == [["s", 2], ["bytes", [195, 169]]]
	proof["type_io_write_string_byte_buffer_case_d"] = state.source_type_io_write_string_byte_buffer_state(false, "\u20ac").get("ops") == [["s", 3], ["bytes", [226, 130, 172]]]
	proof["type_io_write_string_byte_buffer_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_string_byte_buffer_deterministic"] = state.source_type_io_write_string_byte_buffer_state(false, "hi") == result
	proof["type_io_write_string_byte_buffer_stateless"] = state.source_type_io_write_string_byte_buffer_state(false, "hi") == result
	proof["type_io_write_string_byte_buffer_case_e"] = long_ops[0] == ["s", -25536] and long_ops[1][0] == "bytes" and long_ops[1][1].size() == 40000

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStringByteBufferProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
