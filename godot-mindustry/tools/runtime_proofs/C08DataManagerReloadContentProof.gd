extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataManager.reloadContent(boolean) (N2758): reload_arrays flag plus the getPatches()/getContent() lists precomputed; GD emits patcher unapply/apply descriptor ops in Java order with list identity passthrough, then delegates rebuildOrderedAssets to the already-ported N2723 sibling over the type descriptors.
	var patches: Array = ["p1"]
	var content: Array = ["c1"]
	var types: Array = [{"embedded": false, "has_seq": true, "assets": ["a"]}, {"embedded": true, "has_seq": true, "assets": ["b"]}, {"embedded": false, "has_seq": false, "assets": ["c"]}]
	var r0: Dictionary = state.source_data_manager_reload_content_state(true, patches, content, types)
	proof["reload_content_unapply_first"] = r0.get("ops")[0] == ["patcher_unapply", true]
	proof["reload_content_apply_args_identity"] = is_same(r0.get("ops")[1][1], patches) and is_same(r0.get("ops")[1][2], content)
	proof["reload_content_flag_false_passthrough"] = state.source_data_manager_reload_content_state(false, patches, content, types).get("ops")[1][3] == false
	proof["reload_content_rebuild_last"] = r0.get("ops")[2] == ["rebuild_ordered_assets"]
	proof["reload_content_ordered_assets"] = r0.get("ordered_assets") == ["a", "b"]
	proof["reload_content_external_assets"] = r0.get("ordered_external_assets") == ["a"]
	proof["reload_content_ops_count"] = r0.get("ops").size() == 3
	proof["reload_content_empty_lists"] = state.source_data_manager_reload_content_state(true, [], [], []).get("ordered_assets") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerReloadContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
