extends Node

const data_asset_state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- PatchAsset.toString() (N2640):
# PatchAsset.toString() (PatchAsset.java:71-74):
#     public String toString(){
#         return !json.isObject() ? patch : json.prettyPrint(OutputType.minimal, 2);
# Frame: json.prettyPrint (JsonIO family F2) is precomputed; GD only picks
# the pretty string when the JSON is an object, else the raw patch.
# This is the PatchAsset override -- DataAsset.toString() (N2621) is a
# different method and is NOT this slice.

	proof['to_string_value'] = data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json").get("to_string") == "pretty-json"
	proof['to_string_is_string'] = typeof(data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json").get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json") == data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json")
	proof['to_string_returns_string'] = typeof(data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json").get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json").has("to_string")
	proof['to_string_result_size_one'] = data_asset_state.source_patch_asset_to_string_state(true, "raw-patch", "pretty-json").size() == 1
	proof['to_string_raw'] = data_asset_state.source_patch_asset_to_string_state(false, "raw-patch", "pretty-json").get("to_string") == "raw-patch"
	proof['to_string_pretty_passthrough'] = data_asset_state.source_patch_asset_to_string_state(true, "raw", "{ \"a\": 1 }").get("to_string") == "{ \"a\": 1 }"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PatchAssetToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
