extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_data_asset_get_data_state()
	var r2: Dictionary = state.source_data_asset_get_data_state()
	proof["gd_throws_unsupported"] = str(r.get("error")).begins_with("UnsupportedOperationException")
	proof["gd_message_not_implemented"] = r.get("error") == "UnsupportedOperationException: Not implemented"
	proof["gd_data_is_null"] = r.get("data") == null
	proof["gd_second_call_same"] = r2.get("error") == r.get("error") and r2.get("data") == null
	proof["gd_has_error_key"] = r.has("error")
	proof["gd_has_data_key"] = r.has("data")
	proof["gd_error_is_string"] = typeof(r.get("error")) == TYPE_STRING
	proof["gd_data_not_empty_array"] = not (r.get("data") is Array)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetGetDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
