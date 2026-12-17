extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _call(check_rules: Dictionary, context: Dictionary) -> Dictionary:
	return state.source_world_load_map_rules_state("map1", check_rules, context)


func _ready() -> void:
	var proof: Dictionary = {}
	var custom := _call({}, {"custom_loader": true, "invalid_map_initial": true, "generating_initial": true, "state_map_initial": "old"})
	proof["custom_loader_short_circuit"] = custom.get("ops") == [["custom_loader_run", "map1"]] and custom.get("invalid_map") == true and custom.get("state_map") == "old"
	var throw_headless := _call({}, {"load_throws": true, "error": "boom", "headless": true, "invalid_map_initial": false, "generating_initial": true, "state_map_initial": "old"})
	proof["load_throw_headless"] = throw_headless.get("ops") == [["saveio_load", "map1"], ["log_err", "boom"]] and throw_headless.get("generating") == false and throw_headless.get("invalid_map") == false and throw_headless.get("state_map") == "old"
	var throw_ui := _call({}, {"load_throws": true, "error": "boom", "headless": false, "generating_initial": true})
	proof["load_throw_ui"] = throw_ui.get("ops").has(["show_error", "@map.invalid"]) and throw_ui.get("ops").has(["post_menu"]) and throw_ui.get("invalid_map") == true and throw_ui.get("generating") == false
	var nospawn := _call({"pvp": false, "default_team_colored": "Sharded"}, {"default_team_cores": 0})
	var spawned := _call({"pvp": false}, {"default_team_cores": 1})
	proof["no_spawn_default"] = nospawn.get("invalid_map") == true and nospawn.get("ops").has(["show_error", "map.nospawn:Sharded"]) and nospawn.get("ops")[-1] == ["post_menu"] and spawned.get("invalid_map") == false
	var pvp_bad := _call({"pvp": true}, {"default_team_cores": 0, "active_has_core_count": 1})
	var pvp_ok := _call({"pvp": true}, {"default_team_cores": 0, "active_has_core_count": 2})
	proof["pvp_two_cores"] = pvp_bad.get("invalid_map") == true and pvp_bad.get("ops").has(["show_error", "@map.nospawn.pvp"]) and pvp_ok.get("invalid_map") == false
	var attack_bad := _call({"pvp": false, "attack_mode": true, "wave_team_colored": "Crux"}, {"default_team_cores": 1, "wave_team_no_cores": true})
	var attack_ok := _call({"pvp": false, "attack_mode": true}, {"default_team_cores": 1, "wave_team_no_cores": false})
	proof["attack_mode"] = attack_bad.get("invalid_map") == true and attack_bad.get("ops").has(["show_error", "map.nospawn.attack:Crux"]) and attack_ok.get("invalid_map") == false and attack_ok.get("ops").is_empty() == false
	var headless_bad := _call({}, {"headless": true, "any_active_has_core": false})
	proof["headless_no_cores_throw"] = headless_bad.get("throws") == true and headless_bad.get("error") == "Map has no cores!" and headless_bad.get("state_map") == "map1" and not headless_bad.get("ops").has(["post_menu"])
	var valid := _call({"pvp": false}, {"default_team_cores": 2})
	var headless_ok := _call({}, {"headless": true, "any_active_has_core": true})
	proof["valid_map_clean"] = valid.get("invalid_map") == false and valid.get("state_map") == "map1" and valid.get("throws") == false and headless_ok.get("invalid_map") == false
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldLoadMapRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
