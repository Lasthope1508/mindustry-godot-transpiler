extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")


func _page(rects: int, areas: Array, w: int, h: int) -> Dictionary:
	return {"rects_size": rects, "rect_areas": areas, "width": w, "height": h}


func _ready() -> void:
	var proof: Dictionary = {}
	var main_packer := {"pages": [_page(3, [1000.0, 500.0], 100, 50), _page(2, [100.0], 30, 30)]}
	var env_packer := {"pages": [_page(1, [64.0], 64, 64)]}
	# non-debug level returns before packers are evaluated.
	var r0 := state.source_data_image_packer_print_stats_state({"log_level_debug": false, "main_packer": main_packer, "env_packer": env_packer})
	proof["non_debug_early_return"] = r0.get("early_return") == true and r0.get("packers_checked") == false and r0.get("logs").is_empty()
	# null packers are skipped in array order.
	var r1 := state.source_data_image_packer_print_stats_state({"log_level_debug": true, "main_packer": null, "env_packer": null})
	var r1b := state.source_data_image_packer_print_stats_state({"log_level_debug": true, "main_packer": null, "env_packer": env_packer})
	proof["null_packers_skipped"] = r1.get("logs").is_empty() and r1.get("packers_checked") == true and str(r1b.get("logs")[0][1]).contains("Env: ")
	# labels, red/green marker and plural s only when pages > 1.
	var r2 := state.source_data_image_packer_print_stats_state({"log_level_debug": true, "main_packer": main_packer, "env_packer": env_packer})
	var logs: Array = r2.get("logs")
	proof["main_env_labels_and_plural"] = str(logs[0][1]).contains("Main: &fb&lr@ page@&lc (5 sprites)") and logs[0][2] == 2 and logs[0][3] == "s" and str(logs[3][1]).contains("Env: &lg@ page@&lc (1 sprites)") and logs[3][2] == 1 and logs[3][3] == ""
	# percent truncates toward zero: 1500/5000=30, 100/900=11.11 -> 11.
	proof["page_percent_truncation"] = logs[1][5] == 30 and logs[2][5] == 11 and logs[1][2] == 0 and logs[2][2] == 1 and logs[1][3] == 100 and logs[1][4] == 50
	# zero pages: green marker, singular (no s), 0 sprites, no page lines.
	var r3 := state.source_data_image_packer_print_stats_state({"log_level_debug": true, "main_packer": {"pages": []}, "env_packer": null})
	proof["zero_pages_singular"] = r3.get("logs").size() == 1 and str(r3.get("logs")[0][1]).contains("&lg@ page@&lc (0 sprites)") and r3.get("logs")[0][3] == ""
	# same packer object in both slots labels Main twice (identity check).
	var r4 := state.source_data_image_packer_print_stats_state({"log_level_debug": true, "main_packer": env_packer, "env_packer": env_packer})
	proof["same_packer_identity_main_twice"] = str(r4.get("logs")[0][1]).contains("Main: ") and str(r4.get("logs")[2][1]).contains("Main: ")
	# total sprites sums rects.size over pages.
	proof["total_sprites_sum"] = r2.get("totals") == [5, 1]
	# format strings verbatim with @ placeholders.
	proof["log_format_verbatim"] = str(logs[1][1]) == "[Patch Atlas] - [@] @x@ (&lk@% used&fr)" and str(logs[0][1]).begins_with("[Patch Atlas] ")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_DATA_IMAGE_PACKER_PRINT_STATS_PROOF " + JSON.stringify(proof))
	get_tree().quit()
