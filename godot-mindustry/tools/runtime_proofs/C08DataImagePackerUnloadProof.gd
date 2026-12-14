extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var atlas: Dictionary = {"textures": ["t1", "t2"], "regions": [{"name": "a"}, {"name": "b"}], "region_map": {"a": 1, "b": 2, "c": 3}}
	var r: Dictionary = state.source_data_image_packer_unload_state(atlas)
	proof["data_image_packer_unload_atlas_nulled"] = r.get("patch_atlas") == null
	proof["data_image_packer_unload_textures_removed"] = r.get("removed_textures") == ["t1", "t2"]
	proof["data_image_packer_unload_regions_removed"] = r.get("removed_regions") == ["a", "b"]
	proof["data_image_packer_unload_region_map_pruned"] = r.get("region_map") == {"c": 3}
	proof["data_image_packer_unload_dispose_op"] = r.get("ops") == [["dispose_patch_atlas"]]
	proof["data_image_packer_unload_input_not_mutated"] = atlas.get("region_map") == {"a": 1, "b": 2, "c": 3}
	var none: Dictionary = state.source_data_image_packer_unload_state(null)
	proof["data_image_packer_unload_null_no_ops"] = none.get("ops", [1]).is_empty() and none.get("patch_atlas") == null and none.get("removed_textures", [1]).is_empty()
	var empty_atlas: Dictionary = {"textures": [], "regions": [], "region_map": {}}
	proof["data_image_packer_unload_empty_atlas_disposes"] = state.source_data_image_packer_unload_state(empty_atlas).get("ops") == [["dispose_patch_atlas"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataImagePackerUnloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
