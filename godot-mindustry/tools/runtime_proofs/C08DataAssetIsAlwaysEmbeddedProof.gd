extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.isAlwaysEmbedded() (N2621):
	# DataAsset.isAlwaysEmbedded() (DataAsset.java:53-55):
	#     public boolean isAlwaysEmbedded(){
	#         return getType().embedded;
	#     }
	# The frame supplies the embedded flag of
	# the asset type already read; GD only
	# passes it through.
	var embedded_result: Dictionary = state.source_data_asset_is_always_embedded_state(true)
	proof["data_asset_is_always_embedded_true_stays_true"] = embedded_result.get("is_always_embedded") == true
	var plain_result: Dictionary = state.source_data_asset_is_always_embedded_state(false)
	proof["data_asset_is_always_embedded_false_stays_false"] = plain_result.get("is_always_embedded") == false
	proof["data_asset_is_always_embedded_result_is_bool"] = typeof(embedded_result.get("is_always_embedded")) == TYPE_BOOL
	proof["data_asset_is_always_embedded_envelope_single_key"] = embedded_result.size() == 1 and embedded_result.has("is_always_embedded")
	proof["data_asset_is_always_embedded_deterministic"] = state.source_data_asset_is_always_embedded_state(true).get("is_always_embedded") == embedded_result.get("is_always_embedded")
	proof["data_asset_is_always_embedded_patch_is_embedded"] = embedded_result.get("is_always_embedded") == true
	proof["data_asset_is_always_embedded_bundle_not_embedded"] = plain_result.get("is_always_embedded") == false
	proof["data_asset_is_always_embedded_result_is_never_null"] = embedded_result.get("is_always_embedded") != null
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetIsAlwaysEmbeddedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
