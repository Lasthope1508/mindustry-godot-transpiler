extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var region := {"id": "region"}
	var asset := {"id": "asset"}
	var error_region := {"id": "error"}
	var icon := {"id": "icon"}
	var found: Dictionary = state.source_map_objectives_lookup_region_state("string", "duo", region, true, true, asset, error_region, icon, false, null)
	proof["lookup_region_string_found"] = is_same(found.get("out_value"), region) and found.get("branch") == "string_found" and found.get("assets_loaded_evaluated") == false and found.get("ops") == [["atlas_find", "duo"], ["out_set", region]]
	var loaded: Dictionary = state.source_map_objectives_lookup_region_state("string", "tex", region, false, true, asset, error_region, icon, false, null)
	proof["lookup_region_string_asset"] = is_same(loaded.get("out_value"), asset) and loaded.get("assets_loaded_evaluated") == true and loaded.get("ops").has(["assets_get", "tex"])
	var missing: Dictionary = state.source_map_objectives_lookup_region_state("string", "nope", region, false, false, asset, error_region, icon, false, null)
	proof["lookup_region_string_error"] = is_same(missing.get("out_value"), error_region) and missing.get("branch") == "string_error" and missing.get("ops")[missing.get("ops").size() - 2] == ["atlas_find", "error"]
	var unlock: Dictionary = state.source_map_objectives_lookup_region_state("unlockable", "", region, false, false, asset, error_region, icon, false, null)
	proof["lookup_region_unlockable_icon"] = is_same(unlock.get("out_value"), icon) and unlock.get("ops") == [["out_set", icon]] and unlock.get("is_added_evaluated") == false
	var logic: Dictionary = state.source_map_objectives_lookup_region_state("logic_display", "", region, false, false, asset, error_region, icon, true, null)
	proof["lookup_region_logic_added"] = logic.get("ops") == [["ensure_buffer"], ["get_buffer_region"]] and logic.get("out_set") == false and logic.get("is_added_evaluated") == true
	var logic_off: Dictionary = state.source_map_objectives_lookup_region_state("logic_display", "", region, false, false, asset, error_region, icon, false, null)
	proof["lookup_region_logic_not_added_error"] = is_same(logic_off.get("out_value"), error_region) and logic_off.get("branch") == "error" and logic_off.get("is_added_evaluated") == true
	var canvas_tex := {"id": "canvas"}
	var canvas: Dictionary = state.source_map_objectives_lookup_region_state("canvas", "", region, false, false, asset, error_region, icon, true, canvas_tex)
	var canvas_null: Dictionary = state.source_map_objectives_lookup_region_state("canvas", "", region, false, false, asset, error_region, icon, true, null)
	proof["lookup_region_canvas_null_texture"] = is_same(canvas.get("out_value"), canvas_tex) and canvas_null.get("ops") == [["update_texture"]] and canvas_null.get("out_set") == false and canvas_null.get("branch") == "canvas_null"
	var other: Dictionary = state.source_map_objectives_lookup_region_state("other", "", region, false, false, asset, error_region, icon, false, null)
	proof["lookup_region_other_error"] = is_same(other.get("out_value"), error_region) and other.get("is_added_evaluated") == false and other.keys() == ["ops", "out_value", "out_set", "branch", "assets_loaded_evaluated", "is_added_evaluated"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapObjectivesLookupRegionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
