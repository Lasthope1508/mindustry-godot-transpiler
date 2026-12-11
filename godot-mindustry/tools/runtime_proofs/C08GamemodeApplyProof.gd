extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _rules() -> Dictionary:
	return {"wave_timer": false, "waves": false, "infinite_resources": false, "allow_edit_rules": false, "attack_mode": false, "wave_spacing": 0.0, "pvp": false, "enemy_core_build_radius": 0.0, "build_cost_multiplier": 9.0, "build_speed_multiplier": 9.0, "unit_build_speed_multiplier": 9.0, "instant_build": false, "editor": false, "sentinel": 42}


func _ready() -> void:
	var proof: Dictionary = {}

	# Gamemode.apply(Rules) (N2697): preset lambdas
	# Gamemode.java:10-41, apply at 68-71.
	var survival := _rules()
	state.source_gamemode_apply_state("survival", survival, {})
	proof["gamemode_survival_preset"] = survival["wave_timer"] == true and survival["waves"] == true and survival["attack_mode"] == false

	var sandbox := _rules()
	sandbox["wave_timer"] = true
	state.source_gamemode_apply_state("sandbox", sandbox, {})
	proof["gamemode_sandbox_preset"] = sandbox["infinite_resources"] == true and sandbox["allow_edit_rules"] == true and sandbox["waves"] == true and sandbox["wave_timer"] == false

	var attack := _rules()
	var attack_wave := {"infinite_resources": false}
	state.source_gamemode_apply_state("attack", attack, attack_wave)
	proof["gamemode_attack_preset_wave_spacing"] = attack["attack_mode"] == true and attack["wave_timer"] == true and attack["wave_spacing"] == 7200.0
	proof["gamemode_attack_wave_team_infinite"] = attack_wave["infinite_resources"] == true and attack["infinite_resources"] == false

	var pvp := _rules()
	state.source_gamemode_apply_state("pvp", pvp, {})
	proof["gamemode_pvp_preset"] = pvp["pvp"] == true and pvp["enemy_core_build_radius"] == 600.0 and pvp["build_cost_multiplier"] == 1.0 and pvp["build_speed_multiplier"] == 1.0 and pvp["unit_build_speed_multiplier"] == 2.0 and pvp["attack_mode"] == true

	var editor := _rules()
	editor["waves"] = true
	editor["wave_timer"] = true
	state.source_gamemode_apply_state("editor", editor, {})
	proof["gamemode_editor_preset"] = editor["infinite_resources"] == true and editor["instant_build"] == true and editor["editor"] == true and editor["waves"] == false and editor["wave_timer"] == false

	proof["gamemode_untouched_fields_preserved"] = survival["sentinel"] == 42 and pvp["sentinel"] == 42 and editor["build_cost_multiplier"] == 9.0

	var identity_rules := _rules()
	var identity_wave := {"infinite_resources": false}
	var result: Dictionary = state.source_gamemode_apply_state("attack", identity_rules, identity_wave)
	proof["gamemode_identity_return"] = is_same(result.get("rules"), identity_rules) and is_same(result.get("wave_team_rules"), identity_wave)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GamemodeApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
