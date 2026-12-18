extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0 := state.source_particle_weather_load_state({"particle_region": "circle-shadow", "draw_noise": true, "assets_present": true, "noise_path": "noiseAlpha"})
	proof["super_then_region"] = r0.get("ops").slice(0, 2) == [["super_load"], ["atlas_find", "circle-shadow"]]
	proof["noise_asset_loaded"] = ["assets_load", "sprites/noiseAlpha.png", "Texture"] in r0.get("ops")
	var r1 := state.source_particle_weather_load_state({"particle_region": "x", "draw_noise": false, "assets_present": true, "noise_path": "n"})
	proof["no_noise_short_circuit"] = r1.get("assets_checked") == false and r1.get("ops").size() == 2
	var r2 := state.source_particle_weather_load_state({"particle_region": "x", "draw_noise": true, "assets_present": false, "noise_path": "n"})
	proof["assets_null_skips"] = r2.get("assets_checked") == true and r2.get("ops").size() == 2
	var r3 := state.source_particle_weather_load_state({"particle_region": "x", "draw_noise": true, "assets_present": true, "noise_path": "custom/path"})
	proof["noise_path_joined"] = ["assets_load", "sprites/custom/path.png", "Texture"] in r3.get("ops")
	proof["particle_region_verbatim"] = r1.get("region") == "x"
	proof["ops_order"] = r0.get("ops")[2][0] == "assets_load"
	proof["region_returned"] = r0.get("region") == "circle-shadow"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_PARTICLE_WEATHER_LOAD_PROOF " + JSON.stringify(proof))
	get_tree().quit()
