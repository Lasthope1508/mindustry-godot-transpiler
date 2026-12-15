extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var status: Dictionary = {"name": "wet"}
	var weather: Dictionary = {"status": status, "status_duration": 120.0, "status_air": true, "status_ground": false, "sound": null, "sound_vol": 0.1, "sound_vol_min": 0.0, "sound_vol_osc_mag": 0.0, "sound_vol_osc_scl": 20.0}
	var flying: Dictionary = {"grounded": false, "flying": true}
	var grounded: Dictionary = {"grounded": true, "flying": false}
	var ws: Dictionary = {"effect_timer": 0.0, "opacity": 0.5}
	var r: Dictionary = state.source_weather_update_effect_state(weather, ws, [flying, grounded], 1.0, false, 0.0)
	proof["weather_update_effect_timer_reset"] = ws.get("effect_timer") == 115.0
	proof["weather_update_effect_apply_ops"] = r.get("ops") == [{"op": "apply", "unit": flying, "status": status, "duration": 120.0}] and r.get("visited") == 2
	var ws2: Dictionary = {"effect_timer": 10.0, "opacity": 1.0}
	var r2: Dictionary = state.source_weather_update_effect_state(weather, ws2, [flying], 2.5, false, 0.0)
	proof["weather_update_effect_timer_decrement"] = ws2.get("effect_timer") == 7.5 and r2.get("visited") == 0 and r2.get("ops").is_empty()
	var weather_none: Dictionary = {"status": null, "status_duration": 120.0, "status_air": true, "status_ground": true, "sound": null, "sound_vol": 0.1, "sound_vol_min": 0.0, "sound_vol_osc_mag": 0.0, "sound_vol_osc_scl": 20.0}
	var ws3: Dictionary = {"effect_timer": 5.0, "opacity": 1.0}
	var r3: Dictionary = state.source_weather_update_effect_state(weather_none, ws3, [flying], 1.0, false, 0.0)
	proof["weather_update_effect_none_status"] = ws3.get("effect_timer") == 5.0 and r3.get("ops").is_empty()
	var sound: Dictionary = {"name": "rain"}
	var weather_snd: Dictionary = {"status": null, "status_duration": 120.0, "status_air": true, "status_ground": true, "sound": sound, "sound_vol": 0.2, "sound_vol_min": 0.05, "sound_vol_osc_mag": 0.5, "sound_vol_osc_scl": 20.0}
	var ws4: Dictionary = {"effect_timer": 5.0, "opacity": 0.5}
	var r4: Dictionary = state.source_weather_update_effect_state(weather_snd, ws4, [], 1.0, false, -0.4)
	proof["weather_update_effect_sound_volume"] = r4.get("noise_evaluated") == true and is_equal_approx(r4.get("noise"), 0.2) and r4.get("ops").size() == 1 and is_equal_approx(r4.get("ops")[0].get("volume"), 0.2)
	var ws5: Dictionary = {"effect_timer": 5.0, "opacity": 0.0}
	var r5: Dictionary = state.source_weather_update_effect_state(weather_snd, ws5, [], 1.0, false, 0.0)
	proof["weather_update_effect_sound_floor"] = r5.get("ops").size() == 1 and is_equal_approx(r5.get("ops")[0].get("volume"), 0.05)
	var r6: Dictionary = state.source_weather_update_effect_state(weather_snd, ws5, [], 1.0, true, -0.4)
	proof["weather_update_effect_headless_skip"] = r6.get("ops").is_empty() and r6.get("noise_evaluated") == false
	proof["weather_update_effect_state_identity"] = is_same(r.get("state"), ws)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WeatherUpdateEffectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
