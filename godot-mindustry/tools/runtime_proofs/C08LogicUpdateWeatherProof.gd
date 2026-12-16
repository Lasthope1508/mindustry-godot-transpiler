extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var e0: Array = [{"weather": null, "cooldown": 5.0, "always": false, "is_active": false, "intensity": 1.0, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 0.5, "random_dir_y": -0.5}, {"weather": "rain", "cooldown": 5.0, "always": false, "is_active": false, "intensity": 0.7, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 0.5, "random_dir_y": -0.5}]
	var r0: Dictionary = state.source_logic_update_weather_state(e0, 2.0)
	proof["uw_null_weather_removed"] = r0.get("removed") == 1 and r0.get("entries").size() == 1
	proof["uw_cooldown_decrements"] = r0.get("entries")[0].get("cooldown") == 3.0 and r0.get("created").is_empty()
	var e1: Array = [{"weather": "rain", "cooldown": 1.0, "always": false, "is_active": false, "intensity": 0.7, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 0.5, "random_dir_y": -0.5}]
	var r1: Dictionary = state.source_logic_update_weather_state(e1, 2.0)
	proof["uw_create_when_negative"] = r1.get("created").size() == 1
	var e2: Array = [{"weather": "rain", "cooldown": 2.0, "always": false, "is_active": false, "intensity": 0.7, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 0.5, "random_dir_y": -0.5}]
	var r2: Dictionary = state.source_logic_update_weather_state(e2, 2.0)
	proof["uw_zero_cooldown_no_create"] = r2.get("created").is_empty() and r2.get("entries")[0].get("cooldown") == 0.0
	var e3: Array = [{"weather": "snow", "cooldown": 100.0, "always": true, "is_active": false, "intensity": 1.0, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 1.0, "random_dir_y": 0.0}]
	var r3: Dictionary = state.source_logic_update_weather_state(e3, 1.0)
	proof["uw_always_infinite_duration"] = r3.get("created").size() == 1 and is_inf(r3.get("created")[0].get("duration")) and is_inf(r3.get("entries")[0].get("cooldown"))
	var e4: Array = [{"weather": "rain", "cooldown": -5.0, "always": false, "is_active": true, "intensity": 0.7, "random_duration": 10.0, "random_frequency": 3.0, "random_dir_x": 0.5, "random_dir_y": -0.5}]
	var r4: Dictionary = state.source_logic_update_weather_state(e4, 1.0)
	proof["uw_active_blocks_create"] = r4.get("created").is_empty() and r4.get("entries")[0].get("cooldown") == -6.0
	proof["uw_cooldown_reset_sum"] = r1.get("entries")[0].get("cooldown") == 13.0
	proof["uw_create_args_order"] = r1.get("ops").has(["create_weather", "rain", 0.7, 10.0, 0.5, -0.5])
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicUpdateWeatherProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
