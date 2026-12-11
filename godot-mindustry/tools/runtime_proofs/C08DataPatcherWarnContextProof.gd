extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	# --- DataPatcher.warnContext(Content, Fi, String, Object...) (N2709, core/src/mindustry/mod/DataPatcher.java)
	var both: Dictionary = {"currently_applying_patch": {"warnings": ["old"]}, "currently_applying_content": {"content": null, "warnings": []}}
	var r1: Dictionary = state.source_data_patcher_warn_context_state(both, {"minfo_asset": {"warnings": []}}, "f.json", "w@", ["1"])
	proof["data_patcher_warn_context_patch_wins_over_content"] = r1.get("routed_to") == "patch" and r1.get("state").get("currently_applying_patch").get("warnings") == ["old", "w1"]
	var null_content: Dictionary = {"currently_applying_patch": null, "currently_applying_content": {"content": null, "warnings": []}}
	var r2: Dictionary = state.source_data_patcher_warn_context_state(null_content, null, null, "w2", [])
	proof["data_patcher_warn_context_content_asset_null_content"] = r2.get("routed_to") == "content_asset" and r2.get("state").get("currently_applying_content").get("warnings") == ["w2"]
	var null_asset: Dictionary = {"currently_applying_patch": null, "currently_applying_content": {"content": {"minfo_asset": null}, "warnings": []}}
	var r3: Dictionary = state.source_data_patcher_warn_context_state(null_asset, null, null, "w3", [])
	proof["data_patcher_warn_context_content_asset_null_minfo_asset"] = r3.get("routed_to") == "content_asset"
	var has_asset: Dictionary = {"currently_applying_patch": null, "currently_applying_content": {"content": {"minfo_asset": {"warnings": []}}, "warnings": []}}
	var r4: Dictionary = state.source_data_patcher_warn_context_state(has_asset, {"minfo_asset": {"warnings": ["x"]}}, null, "w4", [])
	proof["data_patcher_warn_context_falls_to_current_content_asset"] = r4.get("routed_to") == "current_content_asset" and r4.get("state").get("currently_applying_content").get("warnings").is_empty() and r4.get("current_content").get("minfo_asset").get("warnings") == ["x", "w4"]
	var r5: Dictionary = state.source_data_patcher_warn_context_state({"currently_applying_patch": null, "currently_applying_content": null}, {"minfo_asset": null}, null, "w5", [])
	proof["data_patcher_warn_context_current_content_without_asset_none"] = r5.get("routed_to") == "none"
	proof["data_patcher_warn_context_log_always_emitted"] = r5.get("log_message") == "[ContentPatcher] w5" and r1.get("log_message") == "[ContentPatcher] w1"
	var r6: Dictionary = state.source_data_patcher_warn_context_state(null_content, null, "other.json", "w2", [])
	proof["data_patcher_warn_context_current_file_unused"] = r6.get("formatted") == r2.get("formatted") and r6.get("routed_to") == r2.get("routed_to")
	proof["data_patcher_warn_context_input_state_untouched"] = both.get("currently_applying_patch").get("warnings") == ["old"] and null_content.get("currently_applying_content").get("warnings").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherWarnContextProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
