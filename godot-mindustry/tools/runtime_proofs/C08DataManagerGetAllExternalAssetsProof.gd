extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataManager.getAllExternalAssets() (N2619):
	# DataManager.java:269-271:
	# public Seq<DataAsset> getAllExternalAssets(){
	# return orderedExternalAssets;
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var ordered_external_assets: Array = ["a.png", "b.png"]
	var result: Dictionary = state.source_data_manager_get_all_external_assets_state(ordered_external_assets)
	proof["get_all_external_assets_returns_input_array"] = result.get("external_assets") == ordered_external_assets
	var empty: Dictionary = state.source_data_manager_get_all_external_assets_state([])
	proof["get_all_external_assets_returns_empty_for_empty"] = empty.get("external_assets") == []
	proof["get_all_external_assets_is_array"] = typeof(result.get("external_assets")) == TYPE_ARRAY
	proof["get_all_external_assets_returns_one_key_envelope"] = result.size() == 1 and result.has("external_assets")
	proof["get_all_external_assets_result_has_external_assets_key"] = result.has("external_assets")
	var again: Dictionary = state.source_data_manager_get_all_external_assets_state(ordered_external_assets)
	proof["get_all_external_assets_deterministic"] = again == result
	var third: Dictionary = state.source_data_manager_get_all_external_assets_state(ordered_external_assets)
	proof["get_all_external_assets_stateless_across_calls"] = third == result
	var ordered: Array = ["z.png", "a.png", "m.png"]
	var ordered_result: Dictionary = state.source_data_manager_get_all_external_assets_state(ordered)
	proof["get_all_external_assets_preserves_order"] = ordered_result.get("external_assets") == ordered
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerGetAllExternalAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
