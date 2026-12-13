extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_achievement_complete_state("kill1kEnemies", false, false, true, true, false, "bob")
	proof["complete_calls_service_in_order"] = r.get("calls") == [["complete_achievement", "kill1kEnemies"], ["store_stats"]] and r.get("blocked_by_console") == false and r.get("throws") == false
	proof["complete_does_not_set_completed"] = r.get("completed") == false and r.get("achieved") == false
	var cached: Dictionary = state.source_achievement_complete_state("kill1kEnemies", true, false, true, true, true, "bob")
	proof["complete_already_cached_no_calls"] = cached.get("calls") == [] and cached.get("completed") == true and cached.get("achieved") == true
	var svc: Dictionary = state.source_achievement_complete_state("kill1kEnemies", false, true, true, true, false, "bob")
	proof["complete_service_achieved_no_calls"] = svc.get("calls") == [] and svc.get("completed") == true and svc.get("achieved") == true
	var blocked: Dictionary = state.source_achievement_complete_state("kill1kEnemies", false, false, true, true, true, "bob")
	proof["complete_console_guard_blocks"] = blocked.get("blocked_by_console") == true and blocked.get("calls") == []
	var anuke: Dictionary = state.source_achievement_complete_state("kill1kEnemies", false, false, true, true, true, "anuke")
	proof["complete_anuke_bypasses_guard"] = anuke.get("blocked_by_console") == false and anuke.get("calls").size() == 2
	var open_console: Dictionary = state.source_achievement_complete_state("openConsole", false, false, true, true, true, "bob")
	proof["complete_open_console_bypasses_guard"] = open_console.get("blocked_by_console") == false and open_console.get("calls").size() == 2
	var null_user: Dictionary = state.source_achievement_complete_state("kill1kEnemies", false, false, true, true, true, null)
	proof["complete_null_username_throws"] = null_user.get("throws") == true and null_user.get("calls") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AchievementCompleteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
