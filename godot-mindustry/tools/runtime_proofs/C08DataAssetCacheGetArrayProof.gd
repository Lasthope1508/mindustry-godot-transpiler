extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAssetCache.get(byte[]) (N2664):
	# mod/DataAssetCache.java:
	# public @Nullable Fi get(byte[] shaHash){
	# return get(encodeHash(shaHash));
	# }
	# Frame: the byte array and the hashToFile map arrive
	# precomputed; GD calls this slice's own encodeHash and
	# then the N2651 get(String) function. The hash key in
	# the map is computed here through the slice's own
	# encodeHash, so the proof exercises the delegation chain.

	var sequence: Array = []
	for i in 32:
		sequence.append(i)
	var hash: String = state.source_data_asset_cache_encode_hash_state(sequence).get("hash")
	var by_hash: Dictionary = {}
	by_hash[hash] = "cache/seq"
	var result: Dictionary = state.source_data_asset_cache_get_array_state(sequence, by_hash)
	proof["get_array_found"] = result.get("file") == "cache/seq"
	var zeros: Array = []
	zeros.resize(32)
	zeros.fill(0)
	proof["get_array_missing_is_null"] = state.source_data_asset_cache_get_array_state(zeros, by_hash).get("file") == null
	var short_input: Array = []
	short_input.resize(31)
	short_input.fill(0)
	var short_result: Dictionary = state.source_data_asset_cache_get_array_state(short_input, by_hash)
	proof["get_array_short_input_errors"] = short_result.has("error") and short_result.get("file") == null and short_result.get("error") == "Data must be exactly 32 bytes (length: 31)"
	proof["get_array_one_key_envelope"] = result.size() == 1 and result.has("file")
	proof["get_array_result_is_string"] = typeof(result.get("file")) == TYPE_STRING
	var again: Dictionary = state.source_data_asset_cache_get_array_state(sequence, by_hash)
	proof["get_array_deterministic"] = again == result
	var third: Dictionary = state.source_data_asset_cache_get_array_state(sequence, by_hash)
	proof["get_array_stateless_across_calls"] = third == result
	var empty_result: Dictionary = state.source_data_asset_cache_get_array_state([], by_hash)
	proof["get_array_empty_input_errors"] = empty_result.has("error") and empty_result.get("file") == null and empty_result.get("error") == "Data must be exactly 32 bytes (length: 0)"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheGetArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
