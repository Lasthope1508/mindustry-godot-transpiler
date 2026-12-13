extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataManager.reloadImages(Seq<ImageAsset>) (N2758): images param plus the current getImages() list precomputed; GD pins the identity check images != getImages() with is_same -- a different list is copied in via a set op -- then delegates to the reloadImages() sibling of this same slice over the effective list.
	var images: Array = ["i1", "i2"]
	var types: Array = [{"embedded": false, "has_seq": true, "assets": ["a"]}, {"embedded": true, "has_seq": true, "assets": ["b"]}, {"embedded": false, "has_seq": false, "assets": ["c"]}]
	var same: Dictionary = state.source_data_manager_reload_images_list_state(images, images, types)
	proof["reload_images_list_same_skips_set"] = same.get("set_applied") == false and is_same(same.get("current_images"), images)
	var diff: Dictionary = state.source_data_manager_reload_images_list_state(images, ["old"], types)
	proof["reload_images_list_diff_sets"] = diff.get("set_applied") == true and diff.get("ops")[0][0] == "set_images"
	proof["reload_images_list_set_copies_contents"] = diff.get("current_images") == images and not is_same(diff.get("current_images"), images)
	proof["reload_images_list_delegates_sibling"] = same.get("ops") == state.source_data_manager_reload_images_state(images, types).get("ops")
	proof["reload_images_list_pack_effective_list"] = is_same(diff.get("ops")[2][1], diff.get("current_images"))
	proof["reload_images_list_ordered_assets"] = diff.get("ordered_assets") == ["a", "b"] and diff.get("ordered_external_assets") == ["a"]
	proof["reload_images_list_rebuild_last"] = diff.get("ops")[3] == ["rebuild_ordered_assets"]
	proof["reload_images_list_empty_diff_sets"] = state.source_data_manager_reload_images_list_state([], ["old"], types).get("current_images") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerReloadImagesListProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
