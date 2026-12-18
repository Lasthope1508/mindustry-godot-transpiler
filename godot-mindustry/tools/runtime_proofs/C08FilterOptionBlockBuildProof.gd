extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var blocks: Array = []
	for i in 12:
		blocks.append({"name": "b" + str(i), "localized_name": "Block " + str(i), "ui_icon": "icon" + str(i), "filter_pass": i != 3, "is_air": i == 0})
	var r: Dictionary = state.source_filter_option_block_build_state("floor", "sand", false, "sand-icon", blocks, "b5", true)
	proof["block_build_button_op"] = r.get("ops")[0] == ["table_button", "sand-icon", "sand-icon", 24.0, 4, 12.0] and r.get("supplier_update_evaluations") == 2
	var air: Dictionary = state.source_filter_option_block_build_state("floor", "air", true, "air-icon", blocks, null, false)
	proof["block_build_air_update"] = air.get("ops")[0] == ["table_button", "air-icon", "none", 24.0, 4, 12.0] and air.get("supplier_update_evaluations") == 1
	proof["block_build_grid_filter"] = r.get("filtered_count") == 11 and r.get("dialog_grid").size() == 12 and r.get("dialog_grid")[1][0] == "b1"
	proof["block_build_grid_air"] = r.get("dialog_grid")[0] == ["b0", "none", 32.0, 3, "@none", ["consumer", "dialog_hide", "changed"]]
	proof["block_build_row_break"] = r.get("dialog_grid")[10] == ["row"] and r.get("dialog_grid")[11][0] == "b11"
	var many: Array = []
	for i in 101:
		many.append({"name": "m" + str(i), "localized_name": "M", "ui_icon": "i", "filter_pass": true, "is_air": false})
	var big: Dictionary = state.source_filter_option_block_build_state("floor", "sand", false, "sand-icon", many, null, false)
	proof["block_build_fill_parent"] = r.get("fill_parent") == false and big.get("fill_parent") == true and big.get("dialog_ops").has(["dialog_set_fill_parent", true])
	var fail: Dictionary = state.source_filter_option_block_build_state("floor", "sand", false, "sand-icon", blocks, "b5", false)
	proof["block_build_clipboard"] = r.get("clipboard_lookups") == 3 and r.get("right_click_ops") == [["consumer", "b5"], ["changed"]] and fail.get("clipboard_lookups") == 2 and fail.get("right_click_ops") == [] and air.get("clipboard_lookups") == 1 and air.get("right_click_ops") == [] and r.get("middle_click_ops") == [["set_clipboard", "sand"], ["show_info_fade", "@copied"]]
	proof["block_build_label_last"] = r.get("ops")[r.get("ops").size() - 1] == ["table_add", "@filter.option.floor"] and r.get("dialog_ops")[0] == ["dialog_new", "@filter.option.floor"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FilterOptionBlockBuildProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
