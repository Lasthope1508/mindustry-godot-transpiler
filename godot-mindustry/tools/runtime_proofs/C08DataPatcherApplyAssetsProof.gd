extends Node

const state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = state.source_data_patcher_apply_assets_state(false, false, [], [], true, null, false, [], [], [])
	proof["apply_empty_early_return"] = r0.get("early_return") == true and r0.get("ops").is_empty() and r0.get("applied_after") == false
	var patch: Dictionary = {"patch": "p1", "value_kind": "object", "has_required_planets": false, "name_value": "mypatch", "children": ["block", "item"]}
	var asset: Dictionary = {"path": "thing.json", "name": "thing", "data": "{}", "type": "item", "loadable": true, "current_last_added": "prev", "parse_content": "c1", "parse_throws": false}
	var cont: Dictionary = {"token": "c1", "name": "dp-thing", "mod_name": "dp", "asset_present": true, "source_file": "thing.json", "has_errored": false, "is_unlockable": true, "logic_var_present": false, "logic_var_token": "lv1", "ui_icon_found": false, "content_type": "item"}
	var r1: Dictionary = state.source_data_patcher_apply_assets_state(true, false, [patch], [asset], true, null, false, [cont], [], [{"token": "cb1", "throws": false}])
	proof["apply_unapply_first"] = r1.get("ops")[0] == ["unapply"] and r1.get("applied_after") == true and r1.get("needs_array_fix") == true
	proof["apply_patch_happy_ops"] = r1.get("ops").has(["assign", "block"]) and r1.get("ops").has(["assign", "item"]) and r1.get("patches_after")[0].get("name") == "mypatch" and r1.get("patches_after")[0].get("json_set") == true and r1.get("currently_applying_patch") == null
	var bad: Dictionary = {"patch": "p2", "value_kind": "not_object", "has_required_planets": false, "name_value": "x", "children": []}
	var r2: Dictionary = state.source_data_patcher_apply_assets_state(false, false, [bad], [], false, null, false, [], [], [])
	proof["apply_patch_not_object_caught"] = r2.get("patches_after")[0].get("error") == true and r2.get("patches_after")[0].get("name") == "" and r2.get("patches_after")[0].get("warnings") == ["Patch must be a JSON object."] and r2.get("ops").has(["log_err", "Failed to apply patch: p2"]) and r2.get("finish_parsing_called") == false
	var req: Dictionary = {"patch": "p3", "value_kind": "object", "has_required_planets": true, "required_is_array": false, "required_value": "erekir", "name_value": "n", "children": ["block"]}
	var r3: Dictionary = state.source_data_patcher_apply_assets_state(false, false, [req], [], false, "serpulo", true, [], [], [])
	var r3b: Dictionary = state.source_data_patcher_apply_assets_state(false, false, [req], [], false, "serpulo", false, [], [], [])
	proof["apply_required_planets_headless_skip"] = not r3.get("ops").has(["assign", "block"]) and r3.get("patches_after")[0].get("required_planets_removed") == true and r3.get("patches_after")[0].get("json_set") == false and r3b.get("ops").has(["assign", "block"])
	proof["apply_content_parse_and_icon_warn"] = r1.get("content_after")[0].get("content") == "c1" and r1.get("added_vars") == ["lv1"] and r1.get("ops").has(["add_icon_warning", "c1", "[thing] Could not find an icon. Ensure that you have an image named 'dp-thing' loaded. Remember that imported images always have the 'dp-' prefix automatically applied."])
	var throw_asset: Dictionary = {"path": "bad.json", "name": "bad", "data": "{}", "type": "block", "loadable": true, "current_last_added": "prev", "parse_throws": true, "final_message": "boom", "last_added_after": "partial"}
	var r4: Dictionary = state.source_data_patcher_apply_assets_state(false, false, [], [throw_asset], false, null, true, [], [], [])
	proof["apply_content_throw_removes_last_added"] = r4.get("removed") == ["partial"] and r4.get("content_after")[0].get("errored") == true and r4.get("content_after")[0].get("warnings") == ["boom"] and r4.get("ops").has(["mark_error", "partial", "bad.json"])
	proof["apply_after_callbacks_and_fix"] = r1.get("after_callbacks_run") == ["cb1"] and r1.get("fix_content_arrays_called") == true and r1.get("ops")[r1.get("ops").size() - 1] == ["after_callback", "cb1"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DataPatcherApplyAssetsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
