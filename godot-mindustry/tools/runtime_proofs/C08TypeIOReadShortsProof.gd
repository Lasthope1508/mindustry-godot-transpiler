extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readShorts(Reads) (N2652):
	# TypeIO.java:1199-1206:
	# public static short[] readShorts(Reads read){
	# short length = read.s();
	# short[] out = new short[length];
	# for(int i = 0; i < length; i++){
	# out[i] = read.s();
	# }
	# return out;
	# }
	# Frame: the GD function receives the
	# already-read short length and the shorts
	# the Reads stream would have produced
	# (one read.s() per slot), already read;
	# GD int is 64-bit, frame values stay
	# inside the Java int16 range.

	var shorts: Array = [32767, -32768, 0]
	var result: Dictionary = state.source_type_io_read_shorts_state(3, shorts)
	proof["shorts_value_is_array"] = result.get("shorts") == shorts
	proof["shorts_empty_is_empty"] = state.source_type_io_read_shorts_state(0, []).get("shorts") == []
	proof["shorts_is_array"] = typeof(result.get("shorts")) == TYPE_ARRAY
	proof["shorts_returns_one_key_envelope"] = result.size() == 1 and result.has("shorts")
	proof["shorts_result_has_shorts_key"] = result.has("shorts")
	var again: Dictionary = state.source_type_io_read_shorts_state(3, shorts)
	proof["shorts_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_shorts_state(3, shorts)
	proof["shorts_stateless_across_calls"] = third == result
	proof["shorts_bounds_kept"] = result.get("shorts")[0] == 32767 and result.get("shorts")[1] == -32768

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadShortsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
