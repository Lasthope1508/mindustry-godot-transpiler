extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- DataAsset.setPath(String) (N2679):
	# core/src/mindustry/mod/data/DataAsset.java:37-40
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_data_asset_set_path_state("sprites\\units\\dagger.png")
	proof["set_path_backslashes_normalized"] = result.get("path") == "sprites/units/dagger.png"
	proof["set_path_name_from_original_path"] = result.get("name") == "sprites\\units\\dagger"
	proof["set_path_forward_slash_name"] = state.source_data_asset_set_path_state("a/b/c.tar.gz").get("name") == "c.tar"
	var no_ext: Dictionary = state.source_data_asset_set_path_state("a/b/readme")
	proof["set_path_no_extension"] = no_ext.get("name") == "readme" and no_ext.get("path") == "a/b/readme"
	proof["set_path_dotfile_empty_name"] = state.source_data_asset_set_path_state("a/.hidden").get("name") == ""
	proof["set_path_trailing_slash"] = state.source_data_asset_set_path_state("a/b/").get("name") == ""
	var empty: Dictionary = state.source_data_asset_set_path_state("")
	proof["set_path_empty"] = empty.get("path") == "" and empty.get("name") == ""
	proof["set_path_two_key_envelope"] = result.size() == 2 and result.has("path") and result.has("name")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataAssetSetPathProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
