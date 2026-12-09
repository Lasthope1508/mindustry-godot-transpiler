extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readInts(Reads) (N2652):
	# TypeIO.java:1183-1190:
	# public static int[] readInts(Reads read){
	# short length = read.s();
	# int[] out = new int[length];
	# for(int i = 0; i < length; i++){
	# out[i] = read.i();
	# }
	# return out;
	# }
	# Frame: the GD function receives the
	# already-read short length and the ints
	# the Reads stream would have produced
	# (one read.i() per slot), already read;
	# GD int is 64-bit, frame values stay
	# inside the Java int32 range.

	var ints: Array = [1, -5, 2147483647]
	var result: Dictionary = state.source_type_io_read_ints_state(3, ints)
	proof["ints_value_is_array"] = result.get("ints") == ints
	proof["ints_empty_is_empty"] = state.source_type_io_read_ints_state(0, []).get("ints") == []
	proof["ints_is_array"] = typeof(result.get("ints")) == TYPE_ARRAY
	proof["ints_returns_one_key_envelope"] = result.size() == 1 and result.has("ints")
	proof["ints_result_has_ints_key"] = result.has("ints")
	var again: Dictionary = state.source_type_io_read_ints_state(3, ints)
	proof["ints_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_ints_state(3, ints)
	proof["ints_stateless_across_calls"] = third == result
	proof["ints_negative_kept"] = result.get("ints")[1] == -5 and result.get("ints")[2] == 2147483647

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadIntsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
