extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readStringData(DataInput) (N2655):
	# TypeIO.java:1283-1292:
	# public static String readStringData(DataInput buffer) throws IOException{
	# short slength = buffer.readShort();
	# if(slength != -1){
	# byte[] bytes = new byte[slength];
	# buffer.readFully(bytes);
	# return new String(bytes, charset);
	# }else{
	# return null;
	# }
	# }
	# Frame: the GD function receives the
	# already-read short length and the slength
	# bytes the DataInput would have produced,
	# already read; -1 means "no string" and the
	# result is null, otherwise the bytes decode
	# as UTF-8 (Vars.charset is UTF-8).

	var hello: PackedByteArray = PackedByteArray([104, 101, 108, 108, 111])
	var result: Dictionary = state.source_type_io_read_string_data_state(5, hello)
	proof["string_minus_one_is_null"] = state.source_type_io_read_string_data_state(-1, PackedByteArray()).get("string") == null
	proof["string_bytes_decode"] = result.get("string") == "hello"
	proof["string_is_variant"] = typeof(result.get("string")) == TYPE_STRING
	proof["string_returns_one_key_envelope"] = result.size() == 1 and result.has("string")
	proof["string_result_has_string_key"] = result.has("string")
	var again: Dictionary = state.source_type_io_read_string_data_state(5, hello)
	proof["string_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_string_data_state(5, hello)
	proof["string_stateless_across_calls"] = third == result
	proof["string_zero_length_is_empty"] = state.source_type_io_read_string_data_state(0, PackedByteArray()).get("string") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStringDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
