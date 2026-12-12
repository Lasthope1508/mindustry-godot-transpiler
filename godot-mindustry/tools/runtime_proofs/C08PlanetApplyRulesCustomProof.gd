extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.applyRules(Rules, boolean) (N2724, core/src/mindustry/type/Planet.java)
	var rules: Dictionary = {"attributes": {"heat": 9.0}, "env": 1, "planet": "old", "fog": false, "static_fog": false, "hide_spawns": true, "pause_disabled": true, "attack_mode": false, "wave_team": "crux"}
	var campaign: Dictionary = {"fog": true, "hide_spawns": false, "rts_ai": false, "difficulty_wave_time_multiplier": 2.0, "difficulty_enemy_health_multiplier": 1.5, "difficulty_enemy_spawn_multiplier": 1.0}
	var r: Dictionary = state.source_planet_apply_rules_custom_state(rules, false, {"spores": 0.5}, 31, "serpulo", campaign, {"rts_ai": false}, false, false, [])
	var out: Dictionary = r.get("rules", {})
	proof["planet_apply_rules_custom_attributes_cleared"] = out.get("attributes") == {"spores": 0.5}
	proof["planet_apply_rules_custom_env"] = out.get("env") == 31
	proof["planet_apply_rules_custom_planet"] = out.get("planet") == "serpulo"
	proof["planet_apply_rules_custom_campaign_applied"] = r.get("campaign_applied") == true
	var rc: Dictionary = state.source_planet_apply_rules_custom_state(rules, true, {"spores": 0.5}, 31, "serpulo", campaign, {"rts_ai": false}, false, false, [])
	proof["planet_apply_rules_custom_campaign_skipped"] = rc.get("campaign_applied") == false and rc.get("rules", {}).get("fog") == false
	proof["planet_apply_rules_custom_fog_from_campaign"] = out.get("fog") == true and out.get("static_fog") == true
	proof["planet_apply_rules_custom_setter_fields_kept"] = out.get("wave_team") == "crux"
	proof["planet_apply_rules_custom_input_untouched"] = rules.get("env") == 1 and rules.get("attributes") == {"heat": 9.0}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetApplyRulesCustomProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
