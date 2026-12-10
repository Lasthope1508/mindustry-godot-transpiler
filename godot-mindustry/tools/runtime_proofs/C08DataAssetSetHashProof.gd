extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.setHash(byte[]) (N2679):
	# core/src/mindustry/mod/data/DataAsset.java:31-35
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var zeros: Array = []
	for i in 32:
		zeros.append(0)
	var result: Dictionary = state.source_data_asset_set_hash_state(zeros)
	proof["set_hash_byte_hash_assigned"] = result.get("byte_hash") == zeros
	proof["set_hash_string_hash_encoded"] = result.get("string_hash") == "A".repeat(52)
	proof["set_hash_no_error_on_success"] = not result.has("error")
	var short_result: Dictionary = state.source_data_asset_set_hash_state([1, 2, 3])
	proof["set_hash_short_throws"] = short_result.get("error") == "hash must be 32 bytes long: 3"
	var long_value: Array = []
	for i in 33:
		long_value.append(i)
	proof["set_hash_long_throws"] = state.source_data_asset_set_hash_state(long_value).get("error") == "hash must be 32 bytes long: 33"
	proof["set_hash_error_nulls"] = short_result.get("byte_hash") == null and short_result.get("string_hash") == null
	var ramp: Array = []
	for i in 32:
		ramp.append(i)
	proof["set_hash_delegates_encode"] = state.source_data_asset_set_hash_state(ramp).get("string_hash") == state.source_data_asset_cache_encode_hash_state(ramp).get("hash")
	proof["set_hash_success_two_key_envelope"] = result.size() == 2 and result.has("byte_hash") and result.has("string_hash")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetSetHashProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
