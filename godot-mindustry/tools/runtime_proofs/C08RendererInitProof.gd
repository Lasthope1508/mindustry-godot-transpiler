
extends Node

const state := preload("res://src/game/SourceRendererState.gd")


func _regions() -> Dictionary:
	var regions: Dictionary = {}
	for i in range(16):
		regions["bubble-" + str(i)] = "bubble_region_" + str(i)
	for i in range(12):
		regions["splash-" + str(i)] = "splash_region_" + str(i)
	return regions


func _run(over: Dictionary) -> Dictionary:
	var d := {"prior_planets": "old_planets", "new_planets": "new_planets", "planets_throws": false, "bloom_setting": null, "settings_throws": false, "prior_bloom": "old_bloom", "bloom_after_setup": "new_bloom", "bloom_after_setup_throw": "bloom_partial", "setup_bloom_throws": false, "env_renderers_throws": false, "atlas_regions": _regions(), "error_region": null, "prior_bubbles": [], "prior_splashes": [], "prior_fluid_frames": "old_fluid", "fluid_frames_after_load": "loaded_fluid", "fluid_frames_after_load_throw": "partial_fluid", "load_fluid_frames_throws": false, "prior_client_listeners": 2, "client_listener_throws": false, "assets_load_throws": false, "prior_world_listeners": 1, "world_listener_throws": false, "invoke_events": false, "fluid_frames_after_reload": "reloaded_fluid", "reload_fluid_frames_throws": false, "texture_wrap_throws": false, "texture_filter_throws": false, "background_buffer": "bg_buffer", "background_dispose_throws": false}
	d["prior_bubbles"].resize(16)
	d["prior_splashes"].resize(12)
	d.merge(over, true)
	return state.source_renderer_init_state(d["prior_planets"], d["new_planets"], d["planets_throws"], d["bloom_setting"], d["settings_throws"], d["prior_bloom"], d["bloom_after_setup"], d["bloom_after_setup_throw"], d["setup_bloom_throws"], d["env_renderers_throws"], d["atlas_regions"], d["error_region"], d["prior_bubbles"], d["prior_splashes"], d["prior_fluid_frames"], d["fluid_frames_after_load"], d["fluid_frames_after_load_throw"], d["load_fluid_frames_throws"], d["prior_client_listeners"], d["client_listener_throws"], d["assets_load_throws"], d["prior_world_listeners"], d["world_listener_throws"], d["invoke_events"], d["fluid_frames_after_reload"], d["reload_fluid_frames_throws"], d["texture_wrap_throws"], d["texture_filter_throws"], d["background_buffer"], d["background_dispose_throws"])


func _op_names(r: Dictionary) -> Array:
	var names: Array = []
	for op in r.get("ops"):
		names.append(op[0])
	return names


func _ready() -> void:
	var proof: Dictionary = {}
	var r1 := _run({})
	proof["full_order_and_registration"] = r1.get("planets") == "new_planets" and r1.get("bloom") == "new_bloom" and r1.get("env_renderers_initialized") == true and r1.get("bubbles").size() == 16 and r1.get("bubbles")[15] == "bubble_region_15" and r1.get("splashes").size() == 12 and r1.get("splashes")[11] == "splash_region_11" and r1.get("fluid_frames") == "loaded_fluid" and r1.get("client_load_listeners") == 3 and r1.get("clouds_loaded_assigned") == true and r1.get("world_load_listeners") == 2 and r1.get("thrown_error") == null and _op_names(r1).slice(0, 5) == ["planets_create", "settings_get_bool", "setup_bloom", "env_renderers_init", "atlas_find"] and _op_names(r1).slice(-5) == ["load_fluid_frames", "events_on", "assets_load", "clouds_loaded_assign", "events_on"]
	var r2a := _run({"bloom_setting": false})
	var r2b := _run({"bloom_setting": true})
	proof["bloom_default_and_off"] = r1.get("bloom_setting_resolved") == true and r2a.get("bloom_setting_resolved") == false and r2a.get("bloom") == "old_bloom" and not _op_names(r2a).has("setup_bloom") and r2b.get("bloom") == "new_bloom"
	var r3a := _run({"planets_throws": true})
	var r3b := _run({"settings_throws": true})
	var r3c := _run({"setup_bloom_throws": true})
	var r3d := _run({"env_renderers_throws": true})
	proof["planets_settings_setup_env_throws"] = r3a.get("thrown_stage") == "planets_create" and r3a.get("planets") == "old_planets" and r3b.get("thrown_stage") == "settings_get_bool" and r3b.get("planets") == "new_planets" and r3b.get("bloom_setting_resolved") == null and r3c.get("thrown_stage") == "setup_bloom" and r3c.get("bloom") == "bloom_partial" and r3c.get("env_renderers_initialized") == false and r3d.get("thrown_stage") == "env_renderers_init" and r3d.get("bubbles")[0] == null
	var regions := _regions()
	regions.erase("bubble-3")
	var r4a := _run({"atlas_regions": regions})
	var r4b := _run({"atlas_regions": regions, "error_region": "error_region"})
	var regions2 := _regions()
	regions2["splash-0"] = null
	var r4c := _run({"atlas_regions": regions2, "error_region": "error_region"})
	proof["atlas_missing_partial_and_error_region"] = r4a.get("thrown_stage") == "atlas_find_bubble_3" and r4a.get("bubbles")[2] == "bubble_region_2" and r4a.get("bubbles")[3] == null and r4a.get("splashes")[0] == null and r4b.get("thrown_error") == null and r4b.get("bubbles")[3] == "error_region" and r4c.get("thrown_stage") == "atlas_find_splash_0"
	var r5a := _run({"load_fluid_frames_throws": true})
	var r5b := _run({"client_listener_throws": true})
	var r5c := _run({"world_listener_throws": true})
	proof["load_fluid_and_listener_throws"] = r5a.get("thrown_stage") == "load_fluid_frames" and r5a.get("fluid_frames") == "partial_fluid" and r5a.get("client_load_listeners") == 2 and r5b.get("thrown_stage") == "events_on_client_load" and r5b.get("client_load_listeners") == 2 and r5b.get("clouds_loaded_assigned") == false and r5c.get("thrown_stage") == "events_on_world_load" and r5c.get("clouds_loaded_assigned") == true and r5c.get("world_load_listeners") == 1
	var r6 := _run({"assets_load_throws": true, "invoke_events": true})
	proof["assets_load_throw_world_not_registered"] = r6.get("thrown_stage") == "assets_load" and r6.get("client_load_listeners") == 3 and r6.get("clouds_loaded_assigned") == false and r6.get("world_load_listeners") == 1 and r6.get("client_lambda_result") == "load_fluid_frames" and r6.get("clouds_lambda_result") == null and r6.get("world_lambda_result") == null
	var r7a := _run({"invoke_events": true})
	var r7b := _run({"invoke_events": true, "background_buffer": null})
	proof["lambdas_client_clouds_world"] = r7a.get("client_lambda_result") == "load_fluid_frames" and r7a.get("fluid_frames") == "reloaded_fluid" and r7a.get("clouds_lambda_result") == "wrap_repeat_filter_linear" and r7a.get("world_lambda_result") == "disposed_and_nulled" and r7a.get("background_buffer") == null and r7b.get("world_lambda_result") == "noop_null_buffer"
	var r8a := _run({"invoke_events": true, "reload_fluid_frames_throws": true, "texture_wrap_throws": true, "background_dispose_throws": true})
	var r8b := _run({"invoke_events": true, "texture_filter_throws": true})
	var r8c := _run({"invoke_events": true, "planets_throws": true, "prior_client_listeners": 0, "prior_world_listeners": 0})
	proof["lambda_throws_and_unregistered"] = r8a.get("client_lambda_result") == "throws" and r8a.get("fluid_frames") == "loaded_fluid" and r8a.get("clouds_lambda_result") == "throws_set_wrap" and not _op_names(r8a).has("clouds_set_filter") and r8a.get("world_lambda_result") == "throws_dispose" and r8a.get("background_buffer") == "bg_buffer" and r8b.get("clouds_lambda_result") == "throws_set_filter" and r8c.get("client_lambda_result") == null and r8c.get("clouds_lambda_result") == null and r8c.get("world_lambda_result") == null
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08RENDERER_INIT_PROOF " + JSON.stringify(proof))
	get_tree().quit()
