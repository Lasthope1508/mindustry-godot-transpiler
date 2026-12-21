extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_scatter_filter_apply_state("air", "sand", "air", "boulder", "air", "air", false, 0.01, 0.013, 3, 4)
	proof["block_place"] = r0.get("block") == "boulder" and r0.get("block_branch") == "block"
	var r1 := state.source_scatter_filter_apply_state("air", "sand", "air", "ore-copper", "air", "air", true, 0.01, 0.013, 3, 4)
	proof["overlay_place"] = r1.get("overlay") == "ore-copper" and r1.get("block") == "air" and r1.get("block_branch") == "overlay"
	var r2 := state.source_scatter_filter_apply_state("wall", "sand", "air", "air", "grass", "sand", false, 0.01, 0.013, 3, 4)
	proof["floor_place"] = r2.get("floor") == "grass" and r2.get("floor_replaced") == true and r2.get("block") == "wall"
	var r3 := state.source_scatter_filter_apply_state("air", "sand", "air", "boulder", "grass", "sand", false, 0.01, 0.013, 3, 4)
	proof["both_legs"] = r3.get("block") == "boulder" and r3.get("floor") == "grass" and r3.get("ops").size() == 2
	var r4 := state.source_scatter_filter_apply_state("air", "sand", "air", "boulder", "air", "air", false, 0.013, 0.013, 3, 4)
	proof["chance_equal_passes"] = r4.get("block") == "boulder"
	var r5 := state.source_scatter_filter_apply_state("air", "sand", "air", "boulder", "grass", "air", false, 0.02, 0.013, 3, 4)
	proof["chance_over_fails"] = r5.get("block") == "air" and r5.get("floor") == "sand" and r5.get("chance_evaluated_first") == true and r5.get("chance_evaluated_second") == true
	var r6 := state.source_scatter_filter_apply_state("air", "stone", "air", "boulder", "grass", "sand", false, 0.01, 0.013, 3, 4)
	proof["flooronto_mismatch"] = r6.get("block") == "air" and r6.get("floor") == "stone" and r6.get("ops") == []
	var r7 := state.source_scatter_filter_apply_state("wall", "sand", "air", "boulder", "grass", "air", false, 0.01, 0.013, 3, 4)
	proof["short_circuit_ops"] = r7.get("chance_evaluated_first") == false and r7.get("chance_evaluated_second") == true and r7.get("ops") == [["chance", 3, 4]] and r7.get("floor") == "grass"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_SCATTER_FILTER_APPLY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
