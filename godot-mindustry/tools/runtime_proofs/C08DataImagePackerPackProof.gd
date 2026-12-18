extends Node

const state := preload("res://src/game/SourceDataManagerState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _img(n: String, path: String, gen: bool, w: int, h: int) -> Dictionary:
	return {"name": n, "path": path, "generated": gen, "cache_file": "cache-" + n, "header_ok": true, "type_ok": true, "width": w, "height": h}


func _ready() -> void:
	var proof: Dictionary = {}
	# unload-then-empty early return; no atlas and empty also returns, no time mark.
	var r0 := state.source_data_image_packer_pack_state({"patch_atlas": {"textures": []}, "images": []})
	var r0b := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": []})
	proof["unload_and_empty_early_return"] = r0.get("unload_called") == true and r0.get("early_return") == true and r0.get("patch_atlas") == null and not r0.get("ops").has(["time_mark"]) and r0b.get("unload_called") == false and r0b.get("early_return") == true
	# size probe short-circuits: bad header, bad type, width<=0 (height unchecked), error ignored, counted.
	var imgs: Array = [
		{"name": "a", "path": "a.png", "generated": false, "cache_file": "c", "header_ok": false, "type_ok": true, "width": 10, "height": 10},
		{"name": "b", "path": "b.png", "generated": false, "cache_file": "c", "header_ok": true, "type_ok": false, "width": 10, "height": 10},
		{"name": "c", "path": "c.png", "generated": false, "cache_file": "c", "header_ok": true, "type_ok": true, "width": 0, "height": 10},
		{"name": "d", "path": "d.png", "generated": false, "cache_file": null, "header_ok": true, "type_ok": true, "width": 10, "height": 10},
		_img("e", "e.png", false, 100, 50),
	]
	var r1 := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": imgs, "max_texture_size": 2048, "mobile": false, "elapsed_ms": 7})
	var sr: Array = r1.get("size_results")
	proof["size_probe_short_circuits"] = sr[0].get("type_checked") == false and sr[1].get("width_checked") == false and sr[2].get("height_checked") == false and sr[3].get("header_checked") == false and sr[4].get("outcome") == "counted" and r1.get("total_sum_area") == 5000 and r1.get("max_size") == 100
	# target sizing: sqrt(5000)*1.35=95.4 -> nextPow2 128; clamp floor 128. Cap by maxTextureSize.
	var big := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": [_img("big", "big.png", false, 3000, 3000)], "max_texture_size": 2048, "mobile": true})
	proof["target_size_clamp_and_cap"] = r1.get("target_power") == 128 and r1.get("target_size") == 128 and big.get("target_size") == 2048 and big.get("filter") == "nearest" and r1.get("filter") == "linear"
	# generated prioritized, pending same-name dropped, duplicate pending kept.
	var imgs2: Array = [_img("x", "x.png", false, 10, 10), _img("y", "y.png", true, 10, 10), _img("x", "x2.png", false, 10, 10), _img("y", "y2.png", false, 10, 10), _img("z", "z.png", false, 10, 10), _img("z", "z2.png", false, 10, 10)]
	# make first x generated-name collision: y generated, pending y dropped; x/z duplicates kept
	var r2 := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": imgs2, "max_texture_size": 2048})
	proof["generated_priority_dedupe"] = r2.get("to_pack") == ["y", "x", "x", "z", "z"] and r2.get("main_packed") == ["dp-y", "dp-x", "dp-x", "dp-z", "dp-z"]
	# env: anyEnv short-circuit count, env pack, one-page failure then skip+dispose, warn, reserve regions.
	var env1 := _img("env1", "blocks/environment/env1.png", false, 10, 10)
	env1["pack_error"] = {"kind": "arc_runtime", "message": "does not fit on one page"}
	var env2 := _img("env2", "blocks/environment/env2.png", false, 10, 10)
	var plain := _img("plain", "plain.png", false, 10, 10)
	var reserve := {"width": 64, "height": 32, "x": 5, "y": 7, "texture": "env-tex"}
	var page := {"pixmap": "env-pixmap", "added_rects": ["dp-env2"], "rects": {"dp-env2": {"x": 1.9, "y": 2.9, "width": 10.9, "height": 8.9, "splits": [1, 2], "pads": [3, 4], "offset_x": 2, "offset_y": 1.5, "original_width": 16, "original_height": 16}}}
	var r3 := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": [plain, env1, env2], "env_reserve": reserve, "env_pages": [page], "max_texture_size": 2048, "elapsed_ms": 3})
	var pr: Array = r3.get("pack_results")
	proof["env_failed_one_page_skip_warn"] = r3.get("any_env") == true and r3.get("env_checked") == 2 and r3.get("failed_env") == true and pr[1].get("outcome") == "failed_one_page" and pr[1].get("disposed") == false and pr[2].get("outcome") == "env_skipped_failed" and pr[2].get("disposed") == true and str(r3.get("logs")[0][1]).contains("64x32")
	var er: Array = r3.get("env_regions")
	proof["env_reserve_region_offsets"] = er.size() == 1 and er[0].get("x") == 6 and er[0].get("y") == 9 and er[0].get("width") == 10 and er[0].get("offset_y") == 5 and er[0].get("splits") == [1, 2] and r3.get("atlas_region_map_added").has("dp-env2") and r3.get("atlas_region_map_added").has("dp-plain")
	# errors: pixmap error logged, main-pack one-page also sets failedEnv (bug-faithful), cache null skipped.
	var bad := _img("bad", "bad.png", false, 10, 10)
	bad["pixmap_error"] = {"kind": "other", "message": "boom"}
	var mainfail := _img("mf", "mf.png", false, 10, 10)
	mainfail["pack_error"] = {"kind": "arc_runtime", "message": "one page please"}
	var nocache := _img("nc", "nc.png", false, 10, 10)
	nocache["cache_file"] = null
	var r4 := state.source_data_image_packer_pack_state({"patch_atlas": null, "images": [bad, mainfail, nocache], "max_texture_size": 2048})
	var pr4: Array = r4.get("pack_results")
	proof["error_legs_bug_faithful"] = pr4[0].get("outcome") == "logged_error" and str(r4.get("logs")[0][1]) == "Invalid patch image: bad.png" and pr4[1].get("outcome") == "failed_one_page" and r4.get("failed_env") == true and pr4[2].get("outcome") == "skipped_no_cache" and not r4.get("logs").any(func(l): return l[0] == "warn")
	# final ops order: printStats, forceDispose, atlas merge, debug log; regions list not merged into core atlas.
	var ops: Array = r3.get("ops")
	proof["final_ops_and_atlas_merge"] = ops.has(["print_stats", true]) and ops.find(["force_dispose_packer"]) > ops.find(["print_stats", true]) and ops.has(["force_dispose_env_packer"]) and r3.get("atlas_textures_added") == ["patch_texture"] and str(r3.get("logs")[r3.get("logs").size() - 1][1]).contains("Time to pack")
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_DATA_IMAGE_PACKER_PACK_PROOF " + JSON.stringify(proof))
	get_tree().quit()
