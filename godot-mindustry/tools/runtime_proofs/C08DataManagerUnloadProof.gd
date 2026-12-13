extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# DataManager.unload() (N2758): headless flag precomputed plus the three live lists; GD emits patcher unapply, bundle/packer unload only when not headless, soundLoader unload, then clears all three lists in place (identity kept, contents emptied) in Java order.
	var assets: Array = ["a"]
	var ordered: Array = ["b"]
	var external: Array = ["c"]
	var headless_r: Dictionary = state.source_data_manager_unload_state(true, assets, ordered, external)
	proof["unload_unapply_first"] = headless_r.get("ops")[0] == ["patcher_unapply"]
	proof["unload_headless_skips_bundle_packer"] = not headless_r.get("ops").has(["bundle_loader_unload"]) and not headless_r.get("ops").has(["packer_unload"])
	var windowed: Dictionary = state.source_data_manager_unload_state(false, ["a"], ["b"], ["c"])
	proof["unload_windowed_bundle_then_packer"] = windowed.get("ops")[1] == ["bundle_loader_unload"] and windowed.get("ops")[2] == ["packer_unload"]
	proof["unload_sound_after_guard"] = headless_r.get("ops")[1] == ["sound_loader_unload"] and windowed.get("ops")[3] == ["sound_loader_unload"]
	proof["unload_clears_all_three"] = assets == [] and ordered == [] and external == []
	proof["unload_clear_identity_kept"] = is_same(headless_r.get("assets"), assets) and is_same(headless_r.get("ordered_assets"), ordered) and is_same(headless_r.get("ordered_external_assets"), external)
	proof["unload_clear_ops_last"] = windowed.get("ops").slice(4) == [["clear_assets"], ["clear_ordered_assets"], ["clear_ordered_external_assets"]]
	proof["unload_empty_lists_ok"] = state.source_data_manager_unload_state(true, [], [], []).get("ops").size() == 5
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataManagerUnloadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
