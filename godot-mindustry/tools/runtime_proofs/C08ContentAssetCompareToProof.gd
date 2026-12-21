extends Node

const state := preload("res://src/game/SourceDataAssetState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_content_asset_compare_to_state(true, 6, true, 0, 1, "b", "a")
	proof["content_type_diff"] = r0.get("compare_to") == 6 and r0.get("super_evaluated") == false
	var r1 := state.source_content_asset_compare_to_state(true, 0, true, 4, 1, "a", "b")
	proof["content_type_reverse"] = r1.get("compare_to") == -4
	var r2 := state.source_content_asset_compare_to_state(true, 6, true, 6, 1, "b", "a")
	proof["same_type_path"] = r2.get("compare_to") == 1 and r2.get("super_evaluated") == true
	var r3 := state.source_content_asset_compare_to_state(true, 6, false, 0, 1, "a", "c")
	proof["non_content_super"] = r3.get("compare_to") == -2 and r3.get("content_cmp_evaluated") == false
	var r4 := state.source_content_asset_compare_to_state(true, 6, false, 0, 0, "z", "a")
	proof["super_type_diff"] = r4.get("compare_to") == 1
	var r5 := state.source_content_asset_compare_to_state(true, 6, true, 6, 1, "abc", "a")
	proof["path_magnitude"] = r5.get("compare_to") == 2
	var r6 := state.source_content_asset_compare_to_state(true, 6, true, 6, 1, "same", "same")
	proof["equal_zero"] = r6.get("compare_to") == 0 and r6.get("error") == null
	var r7 := state.source_content_asset_compare_to_state(false, 6, false, 0, 1, "a", "b")
	proof["null_asset_npe"] = r7.get("compare_to") == null and r7.get("error") == "NullPointerException" and r7.get("super_evaluated") == true
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_CONTENT_ASSET_COMPARE_TO_PROOF " + JSON.stringify(proof))
	get_tree().quit()
