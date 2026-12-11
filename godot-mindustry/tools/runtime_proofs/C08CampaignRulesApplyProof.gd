extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _f32(value: float) -> float:
	var buf := PackedByteArray()
	buf.resize(4)
	buf.encode_float(0, value)
	return buf.decode_float(0)


func _campaign() -> Dictionary:
	# Difficulty.hard multipliers: enemyHealth 1.25,
	# enemySpawn 1.5, waveTime 0.8 (Difficulty.java:11).
	return {"fog": true, "hide_spawns": true, "random_wave_ai": true, "pause_disabled": true, "rts_ai": true, "sector_invasion": true, "legacy_launch_pads": true, "clear_sector_on_lose": true, "difficulty_enemy_health_multiplier": 1.25, "difficulty_enemy_spawn_multiplier": 1.5, "difficulty_wave_time_multiplier": 0.8}


func _rules() -> Dictionary:
	return {"static_fog": false, "fog": false, "hide_spawns": false, "random_wave_ai": false, "pause_disabled": false, "objective_timer_multiplier": 1.0, "attack_mode": true, "wave_team": 2, "sector_invasion": false, "legacy_launch_pads": false, "clear_sector_on_lose": false}


func _wave_team_rules() -> Dictionary:
	return {"rts_ai": false, "rts_max_squad": 0, "block_health_multiplier": 1.0, "unit_health_multiplier": 1.0, "unit_cost_multiplier": 1.0, "unit_build_speed_multiplier": 1.0}


func _ready() -> void:
	var proof: Dictionary = {}

	# CampaignRules.apply(Planet, Rules) (N2697).
	var rules := _rules()
	var wave := _wave_team_rules()
	var units := [{"team": 2, "is_player": false}, {"team": 2, "is_player": true}, {"team": 1, "is_player": false}, {"team": 2, "is_player": false}]
	var result: Dictionary = state.source_campaign_rules_apply_state(_campaign(), rules, wave, true, true, units)
	proof["campaign_fog_static_fog_and_flags"] = rules["static_fog"] == true and rules["fog"] == true and rules["hide_spawns"] == true and rules["random_wave_ai"] == true and rules["pause_disabled"] == true
	proof["campaign_objective_timer_multiplier_hard"] = rules["objective_timer_multiplier"] == _f32(0.8)
	proof["campaign_rts_swap_resets_wave_units"] = wave["rts_ai"] == true and wave["rts_max_squad"] == 15 and result.get("reset_unit_indexes") == [0, 3]
	proof["campaign_unapplied_fields_untouched"] = rules["sector_invasion"] == false and rules["legacy_launch_pads"] == false and rules["clear_sector_on_lose"] == false and is_same(result.get("rules"), rules)

	var wave2 := _wave_team_rules()
	wave2["rts_ai"] = true
	var result2: Dictionary = state.source_campaign_rules_apply_state(_campaign(), _rules(), wave2, true, true, units)
	proof["campaign_rts_no_swap_no_reset"] = wave2["rts_ai"] == true and wave2["rts_max_squad"] == 15 and result2.get("reset_unit_indexes") == []

	var rules3 := _rules()
	rules3["attack_mode"] = false
	var wave3 := _wave_team_rules()
	wave3["rts_ai"] = true
	var result3: Dictionary = state.source_campaign_rules_apply_state(_campaign(), rules3, wave3, true, true, units)
	proof["campaign_rts_disabled_by_attack_mode"] = wave3["rts_ai"] == false and result3.get("reset_unit_indexes") == [0, 3]

	var wave4 := _wave_team_rules()
	wave4["rts_max_squad"] = 7
	var result4: Dictionary = state.source_campaign_rules_apply_state(_campaign(), _rules(), wave4, false, true, units)
	proof["campaign_rts_skipped_without_planet_rule"] = wave4["rts_ai"] == false and wave4["rts_max_squad"] == 7 and result4.get("reset_unit_indexes") == []

	# Difficulty.eradication: enemyHealth 1.5, enemySpawn 2,
	# waveTime 0.6 (Difficulty.java:12).
	var campaign5 := _campaign()
	campaign5["difficulty_enemy_health_multiplier"] = 1.5
	campaign5["difficulty_enemy_spawn_multiplier"] = 2.0
	campaign5["difficulty_wave_time_multiplier"] = 0.6
	var rules5 := _rules()
	var wave5 := _wave_team_rules()
	state.source_campaign_rules_apply_state(campaign5, rules5, wave5, false, false, [])
	proof["campaign_difficulty_team_multipliers_eradication"] = wave5["block_health_multiplier"] == _f32(1.5) and wave5["unit_health_multiplier"] == _f32(1.5) and wave5["unit_cost_multiplier"] == _f32(0.5) and wave5["unit_build_speed_multiplier"] == _f32(2.0) and rules5["objective_timer_multiplier"] == _f32(0.6)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CampaignRulesApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
