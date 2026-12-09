extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readString(Reads) (N2652):
	# TypeIO.java:1136-1143:
	# public static String readString(Reads read){
	# byte exists = read.b();
	# if(exists != 0){
	# return read.str();
	# }else{
	# return null;
	# }
	# Frame: the GD function receives the
	# already-read exists byte and the string
	# read.str() would return, precomputed;
	# exists == 0 means "no string" and the
	# result is null.

	var result: Dictionary = state.source_type_io_read_string_state(1, "hello")
	proof["string_exists_is_text"] = result.get("string") == "hello"
	proof["string_zero_is_null"] = state.source_type_io_read_string_state(0, null).get("string") == null
	proof["string_is_variant"] = typeof(result.get("string")) == TYPE_STRING
	proof["string_returns_one_key_envelope"] = result.size() == 1 and result.has("string")
	proof["string_result_has_string_key"] = result.has("string")
	var again: Dictionary = state.source_type_io_read_string_state(1, "hello")
	proof["string_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_string_state(1, "hello")
	proof["string_stateless_across_calls"] = third == result
	proof["string_empty_is_empty"] = state.source_type_io_read_string_state(1, "").get("string") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
