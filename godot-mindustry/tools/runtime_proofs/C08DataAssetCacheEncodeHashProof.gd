extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAssetCache.encodeHash(byte[]) (N2664):
	# mod/DataAssetCache.java:
	# public static String encodeHash(byte[] data){
	# if(data.length != 32) throw new IllegalArgumentException(...);
	# ... base32 without padding, 52 chars ...
	# return new String(out);
	# Vectors cross-checked against an independent Python
	# implementation of the same Java algorithm (2026-12-10),
	# which also reproduces both N2645 pinned vectors
	# (sha256("hello") and sha256("")).

	var zeros: Array = []
	zeros.resize(32)
	zeros.fill(0)
	var zeros_hash: String = state.source_data_asset_cache_encode_hash_state(zeros).get("hash")
	proof["encode_hash_all_zero"] = zeros_hash == "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
	proof["encode_hash_length_52"] = zeros_hash.length() == 52
	var sequence: Array = []
	for i in 32:
		sequence.append(i)
	var encoded_seq: String = state.source_data_asset_cache_encode_hash_state(sequence).get("hash")
	var alphabet := "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567"
	var alphabet_ok := true
	for i in encoded_seq.length():
		if alphabet.find(encoded_seq.substr(i, 1)) < 0:
			alphabet_ok = false
	proof["encode_hash_alphabet_only"] = alphabet_ok
	proof["encode_hash_known_sequence"] = encoded_seq == "AAAQEAYEAUDAOCAJBIFQYDIOB4IBCEQTCQKRMFYYDENBWHA5DYPQ"
	proof["encode_hash_deterministic"] = state.source_data_asset_cache_encode_hash_state(sequence) == state.source_data_asset_cache_encode_hash_state(sequence)
	var short_input: Array = []
	short_input.resize(31)
	short_input.fill(0)
	var short_result: Dictionary = state.source_data_asset_cache_encode_hash_state(short_input)
	proof["encode_hash_short_input_errors"] = short_result.has("error") and short_result.get("hash") == null and short_result.get("error") == "Data must be exactly 32 bytes (length: 31)"
	var empty_result: Dictionary = state.source_data_asset_cache_encode_hash_state([])
	proof["encode_hash_empty_input_errors"] = empty_result.has("error") and empty_result.get("hash") == null and empty_result.get("error") == "Data must be exactly 32 bytes (length: 0)"
	proof["encode_hash_result_is_string"] = typeof(zeros_hash) == TYPE_STRING

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetCacheEncodeHashProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
