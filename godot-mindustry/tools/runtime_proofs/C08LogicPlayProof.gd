extends Node

const state := preload("res://src/game/SourceGameLoopRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var teams: Array = [{"name": "sharded", "has_core": true, "items": {"copper": 50}, "storage_capacity": 100, "cores": ["c1", "c2"]}, {"name": "crux", "has_core": false, "items": {}, "storage_capacity": 0, "cores": ["c3"]}]
	var loadout: Array = [{"item": "copper", "amount": 80}, {"item": "lead", "amount": 30}]
	var r0: Dictionary = state.source_logic_play_state(0.0, 100.0, false, 2.0, true, false, false, loadout, teams)
	proof["lp_wavetime_double_spacing"] = r0.get("wavetime") == 200.0
	var r1: Dictionary = state.source_logic_play_state(50.0, 100.0, true, 2.0, false, false, false, loadout, teams)
	proof["lp_wavetime_initial_campaign_mult"] = r1.get("wavetime") == 100.0
	proof["lp_items_non_campaign"] = r0.get("starting_items_applied") == true and r0.get("allow_launch_checked") == false
	var r1b: Dictionary = state.source_logic_play_state(50.0, 100.0, true, 1.0, true, false, false, loadout, teams)
	proof["lp_items_blocked_campaign_loadout"] = r1.get("starting_items_applied") == true and r1.get("preset_checked") == false and r1b.get("starting_items_applied") == false and r1b.get("preset_checked") == true
	var r2: Dictionary = state.source_logic_play_state(50.0, 100.0, true, 1.0, true, true, true, loadout, teams)
	proof["lp_items_preset_allows"] = r2.get("starting_items_applied") == true and r2.get("preset_checked") == true
	proof["lp_cap_storage"] = r0.get("teams")[0].get("items").get("copper") == 80 and r0.get("teams")[0].get("items").get("lead") == 30
	var r3: Dictionary = state.source_logic_play_state(0.0, 100.0, false, 1.0, true, false, false, [{"item": "copper", "amount": 150}], teams)
	proof["lp_clear_before_add"] = r3.get("teams")[0].get("items").get("copper") == 100
	proof["lp_heal_all_cores"] = r1.get("teams")[0].get("healed_cores") == ["c1", "c2"] and r1.get("teams")[1].get("healed_cores") == ["c3"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicPlayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
