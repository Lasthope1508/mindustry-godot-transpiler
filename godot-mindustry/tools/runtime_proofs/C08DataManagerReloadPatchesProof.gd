extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataManager.reloadPatches(Seq<PatchAsset>) (N2758): patches param plus the current getPatches() list precomputed; GD pins the identity check patches != getPatches() with is_same -- a different list is copied in via a set op (result equals the param contents but is not the param itself), the same list skips the set; then patcher unapply/apply ops (apply receives the patches param identity) and the rebuildOrderedAssets sibling delegate.
	var patches: Array = ["p1", "p2"]
	var content: Array = ["c1"]
	var types: Array = [{"embedded": false, "has_seq": true, "assets": ["a"]}, {"embedded": true, "has_seq": true, "assets": ["b"]}, {"embedded": false, "has_seq": false, "assets": ["c"]}]
	var same: Dictionary = state.source_data_manager_reload_patches_state(patches, patches, content, types)
	proof["reload_patches_same_skips_set"] = same.get("set_applied") == false and is_same(same.get("current_patches"), patches) and same.get("ops").size() == 3
	var diff: Dictionary = state.source_data_manager_reload_patches_state(patches, ["old"], content, types)
	proof["reload_patches_diff_sets"] = diff.get("set_applied") == true and diff.get("ops")[0][0] == "set_patches"
	proof["reload_patches_set_copies_contents"] = diff.get("current_patches") == patches and not is_same(diff.get("current_patches"), patches)
	proof["reload_patches_apply_param_identity"] = is_same(diff.get("ops")[2][1], patches) and is_same(diff.get("ops")[2][2], content)
	proof["reload_patches_unapply_before_apply"] = diff.get("ops")[1] == ["patcher_unapply"]
	proof["reload_patches_rebuild_last"] = diff.get("ops")[3] == ["rebuild_ordered_assets"]
	proof["reload_patches_ordered_assets"] = diff.get("ordered_assets") == ["a", "b"] and diff.get("ordered_external_assets") == ["a"]
	proof["reload_patches_empty_diff_sets"] = state.source_data_manager_reload_patches_state([], ["old"], content, types).get("current_patches") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerReloadPatchesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
