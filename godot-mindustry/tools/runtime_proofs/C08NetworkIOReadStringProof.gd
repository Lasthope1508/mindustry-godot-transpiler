extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetworkIO.readString(ByteBuffer) (N2655):
	# NetworkIO.java:223-228:
	# private static String readString(ByteBuffer buffer){
	# short length = (short)(buffer.get() & 0xff);
	# byte[] bytes = new byte[length];
	# buffer.get(bytes);
	# return new String(bytes, charset);
	# }
	# Frame: the GD function receives the
	# already-read unsigned-byte length (0..255)
	# and the length bytes the ByteBuffer would
	# have produced, already read; the bytes
	# decode as UTF-8 (Vars.charset is UTF-8).
	# Unlike TypeIO.readString(ByteBuffer) there
	# is no -1 null sentinel -- length is always
	# 0..255.

	var hello: PackedByteArray = PackedByteArray([104, 101, 108, 108, 111])
	var result: Dictionary = state.source_network_io_read_string_state(5, hello)
	proof["string_zero_length_is_empty"] = state.source_network_io_read_string_state(0, PackedByteArray()).get("string") == ""
	proof["string_bytes_decode"] = result.get("string") == "hello"
	proof["string_is_variant"] = typeof(result.get("string")) == TYPE_STRING
	proof["string_returns_one_key_envelope"] = result.size() == 1 and result.has("string")
	proof["string_result_has_string_key"] = result.has("string")
	var again: Dictionary = state.source_network_io_read_string_state(5, hello)
	proof["string_deterministic"] = again == result
	var third: Dictionary = state.source_network_io_read_string_state(5, hello)
	proof["string_stateless_across_calls"] = third == result
	var long_bytes: PackedByteArray = PackedByteArray()
	long_bytes.resize(200)
	long_bytes.fill(97)
	proof["string_long_unsigned_length"] = state.source_network_io_read_string_state(200, long_bytes).get("string") == "a".repeat(200)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetworkIOReadStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
