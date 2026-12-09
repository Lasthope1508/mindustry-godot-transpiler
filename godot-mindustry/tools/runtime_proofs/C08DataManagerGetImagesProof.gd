extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.getImages() (N2619):
	# DataManager.java:285-287:
	# public Seq<ImageAsset> getImages(){
	# return getAssets(DataAssetType.image);
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var type_assets: Array = ["a.png", "b.png"]
	var result: Dictionary = state.source_data_manager_get_images_state(type_assets)
	proof["get_images_returns_input_array"] = result.get("assets") == type_assets
	var empty: Dictionary = state.source_data_manager_get_images_state([])
	proof["get_images_returns_empty_for_empty"] = empty.get("assets") == []
	proof["get_images_is_array"] = typeof(result.get("assets")) == TYPE_ARRAY
	proof["get_images_returns_one_key_envelope"] = result.size() == 1 and result.has("assets")
	proof["get_images_result_has_assets_key"] = result.has("assets")
	var again: Dictionary = state.source_data_manager_get_images_state(type_assets)
	proof["get_images_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_get_images_state(type_assets)
	proof["get_images_stateless_across_calls"] = third == result
	var direct: Dictionary = state.source_data_manager_get_assets_state(type_assets)
	proof["get_images_delegates_to_get_assets"] = result == direct
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerGetImagesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
