extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func call_load_async(overrides: Dictionary) -> Dictionary:
	var a: Dictionary = {
		"mods": [{"name": "alpha", "enabled": true, "sprites": 3, "overrides": 1, "has_main": true}],
		"tasks": [{"get_throws": false, "pack_null": false, "run_throws": false}],
		"linear_setting": true,
		"page_type_textures": {"tex-main": "main", "tex-env": "environment", "tex-ui": "ui", "tex-rubble": "rubble"},
		"atlas_regions": [],
		"packed_names": [],
		"packed_regions": {},
		"shadow_textures": {},
		"shadow_has": [],
		"probe_names": [],
		"probe_regions": [],
		"content_map": [],
		"texture_resize": {},
		"atlas_textures_size": 4,
		"time_since_ms": 123,
		"flush_pixmap_disposed": false,
	}
	for key in overrides:
		a[key] = overrides[key]
	return state.source_mods_load_async_state(a["mods"], a["tasks"], a["linear_setting"], a["page_type_textures"], a["atlas_regions"], a["packed_names"], a["packed_regions"], a["shadow_textures"], a["shadow_has"], a["probe_names"], a["probe_regions"], a["content_map"], a["texture_resize"], a["atlas_textures_size"], a["time_since_ms"], a["flush_pixmap_disposed"])


func _ready() -> void:
	var proof: Dictionary = {}

	var r0: Dictionary = call_load_async({"mods": [{"name": "off", "enabled": false, "sprites": 5, "overrides": 0, "has_main": false}]})
	proof["load_async_no_enabled"] = r0.get("returned_early") == true and r0.get("stage") == "no_enabled" and r0.get("ops").is_empty() and r0.get("total_sprites") == 0

	var r1: Dictionary = call_load_async({"mods": [{"name": "alpha", "enabled": true, "sprites": 3, "overrides": 1, "has_main": true}, {"name": "empty", "enabled": true, "sprites": 0, "overrides": 0, "has_main": true}, {"name": "off", "enabled": false, "sprites": 9, "overrides": 9, "has_main": true}]})
	proof["load_async_pack_mods"] = r1.get("total_sprites") == 4 and r1.get("ops").has(["pack_sprites", "alpha", true, 3]) and r1.get("ops").has(["pack_sprites", "alpha", false, 1]) and r1.get("ops").has(["main_pack_sprites", "alpha"]) and r1.get("ops").has(["log_debug_packed", 4, "alpha"]) and not str(r1.get("ops")).contains("main_pack_sprites\", \"empty") and not str(r1.get("ops")).contains("\"off\"")

	var r2: Dictionary = call_load_async({"tasks": []})
	proof["load_async_no_tasks"] = r2.get("returned_early") == true and r2.get("stage") == "no_tasks" and r2.get("total_sprites") == 4 and r2.get("filter") == null

	var r3: Dictionary = call_load_async({"tasks": [{"get_throws": true, "pack_null": false, "run_throws": false}, {"get_throws": false, "pack_null": true, "run_throws": false}, {"get_throws": false, "pack_null": false, "run_throws": true}, {"get_throws": false, "pack_null": false, "run_throws": false}]})
	proof["load_async_task_errors"] = r3.get("ops").has(["task_get_error"]) and r3.get("ops").has(["task_pack_null"]) and r3.get("ops").has(["log_err", "Failed to fit image into the spritesheet, skipping."]) and r3.get("ops").has(["pack_run"]) and r3.get("ops").has(["log_debug_total_sprites", 4])

	var regions: Array = [
		{"name": "small", "texture": "tex-main", "width": 8, "height": 8, "splits": null, "pads": null},
		{"name": "big", "texture": "tex-main", "width": 64, "height": 16, "splits": [1, 2], "pads": null},
		{"name": "mid", "texture": "tex-unknown", "width": 32, "height": 32, "splits": null, "pads": null},
		{"name": "stone", "texture": "tex-env", "width": 16, "height": 16, "splits": null, "pads": null},
		{"name": "already", "texture": "tex-ui", "width": 99, "height": 99, "splits": null, "pads": null},
	]
	var r4: Dictionary = call_load_async({"atlas_regions": regions, "packed_names": ["already"], "linear_setting": false})
	proof["load_async_entries_sort"] = r4.get("entries").get("main") == ["big", "mid", "small"] and r4.get("entries").get("environment") == ["stone"] and r4.get("entries").get("ui").is_empty() and r4.get("filter") == "nearest" and r4.get("ops").has(["packer_add", "main", "big", [1, 2], null])

	var r5: Dictionary = call_load_async({"packed_regions": {"duo": [10, 20, 30, 40], "error": [0, 0, 1, 1]}, "shadow_textures": {"duo": "tex-main"}, "shadow_has": ["shadow-only"], "probe_names": ["duo", "shadow-only", "missing"], "probe_regions": [{"name": "duo", "is_error": false}, {"name": "error", "is_error": true}]})
	proof["load_async_shadow_atlas"] = r5.get("shadow_results").has(["white", "white_region"]) and r5.get("shadow_results").has(["find", "duo", "tex-main", 10, 20, 30, 40, "duo", "pixmap_region"]) and r5.get("shadow_results").has(["find", "missing", "shadow_find"]) and r5.get("shadow_results").has(["has", "shadow-only", true]) and r5.get("shadow_results").has(["has", "missing", false]) and r5.get("shadow_results").has(["find_def", "missing", "def"]) and r5.get("shadow_results").has(["get_pixmap", "missing", [0, 0, 1, 1]]) and r5.get("shadow_results").has(["is_found", "error", false]) and r5.get("shadow_results").has(["is_found", "duo", true])

	var content_map: Array = [[{"name": "mod-block", "unlockable": true, "has_mod": true, "generate_icons": true, "pregenerated": false}, {"name": "pregen", "unlockable": true, "has_mod": true, "generate_icons": true, "pregenerated": true}], [{"name": "vanilla", "unlockable": true, "has_mod": false, "generate_icons": true, "pregenerated": false}, {"name": "plain", "unlockable": false, "has_mod": true, "generate_icons": true, "pregenerated": false}]]
	var r6: Dictionary = call_load_async({"content_map": content_map})
	proof["load_async_content_icons"] = r6.get("ops").has(["content_load", "mod-block"]) and r6.get("ops").has(["content_create_icons", "mod-block"]) and r6.get("ops").has(["content_load_icon", "pregen"]) and not r6.get("ops").has(["content_create_icons", "pregen"]) and not str(r6.get("ops")).contains("vanilla") and not str(r6.get("ops")).contains("\"plain\"")

	var r7: Dictionary = call_load_async({"texture_resize": {"duo": 2.0}, "flush_pixmap_disposed": true})
	var r7b: Dictionary = call_load_async({})
	proof["load_async_flush"] = r7.get("stage") == "done" and r7.get("total_pages") == 4 and r7.get("total_time_ms") == 123 and r7.get("flush_get_pixmap").get("throws") == "Calling getPixmap outside of createIcons is not supported!" and r7b.get("flush_get_pixmap").get("throws") == null and r7.get("ops").has(["packer_flush", "linear"]) and r7.get("ops").has(["atlas_find_scale", "duo", 2.0]) and r7.get("ops").has(["set_error_region", "error"]) and r7.get("ops").has(["fire_atlas_pack_event"]) and r7.get("ops").has(["log_debug_total_time", 123])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadAsyncProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
