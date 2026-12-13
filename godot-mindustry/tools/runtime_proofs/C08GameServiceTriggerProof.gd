extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_game_service_trigger_state("impactPower", "powerupImpactReactor", false, false, true, true, true, false, "bob")
	proof["trigger_registers_event"] = r.get("registered") == true
	proof["trigger_campaign_completes"] = r.get("complete_called") == true and r.get("calls") == [["complete_achievement", "powerupImpactReactor"], ["store_stats"]]
	var off: Dictionary = state.source_game_service_trigger_state("impactPower", "powerupImpactReactor", false, false, false, true, true, false, "bob")
	proof["trigger_non_campaign_no_complete"] = off.get("complete_called") == false and off.get("calls") == [] and off.get("registered") == true
	proof["trigger_registration_descriptor"] = r.get("registration") == ["events_run", "impactPower"] and off.get("registration") == ["events_run", "impactPower"]
	var done: Dictionary = state.source_game_service_trigger_state("impactPower", "powerupImpactReactor", true, false, true, true, true, false, "bob")
	proof["trigger_already_achieved_no_calls"] = done.get("complete_called") == true and done.get("calls") == [] and done.get("completed") == true
	var guarded: Dictionary = state.source_game_service_trigger_state("impactPower", "powerupImpactReactor", false, false, true, true, true, true, "bob")
	proof["trigger_console_guard_blocks"] = guarded.get("blocked_by_console") == true and guarded.get("calls") == []
	var boom: Dictionary = state.source_game_service_trigger_state("impactPower", "powerupImpactReactor", false, false, true, true, true, true, null)
	proof["trigger_throws_on_null_username"] = boom.get("throws") == true and boom.get("calls") == []
	proof["trigger_echoes_trigger_name"] = r.get("trigger") == "impactPower" and r.get("achievement") == "powerupImpactReactor" and r.get("campaign") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceTriggerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
