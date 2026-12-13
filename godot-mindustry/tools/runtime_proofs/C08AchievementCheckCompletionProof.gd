extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_achievement_check_completion_state("kill1kEnemies", false, false, true, 1000, 1000, true, true, false, "bob")
	proof["check_at_goal_triggers"] = r.get("triggered") == true and r.get("stat_evaluated") == true
	var below: Dictionary = state.source_achievement_check_completion_state("kill1kEnemies", false, false, true, 999, 1000, true, true, false, "bob")
	proof["check_below_goal_no_trigger"] = below.get("triggered") == false and below.get("calls") == [] and below.get("stat_evaluated") == true
	var no_stat: Dictionary = state.source_achievement_check_completion_state("defeatAttack5Waves", false, false, false, 999999, 0, true, true, false, "bob")
	proof["check_no_stat_never_triggers"] = no_stat.get("triggered") == false and no_stat.get("stat_evaluated") == false
	var done: Dictionary = state.source_achievement_check_completion_state("kill1kEnemies", true, false, true, 5000, 1000, true, true, false, "bob")
	proof["check_achieved_short_circuits_stat"] = done.get("triggered") == false and done.get("stat_evaluated") == false and done.get("achieved") == true
	proof["check_stat_evaluated_flag"] = typeof(r.get("stat_evaluated")) == TYPE_BOOL and typeof(below.get("stat_evaluated")) == TYPE_BOOL
	var blocked: Dictionary = state.source_achievement_check_completion_state("kill1kEnemies", false, false, true, 1000, 1000, true, true, true, "bob")
	proof["check_console_guard_blocks_complete"] = blocked.get("triggered") == true and blocked.get("blocked_by_console") == true and blocked.get("calls") == []
	proof["check_triggered_calls_shape"] = r.get("calls") == [["complete_achievement", "kill1kEnemies"], ["store_stats"]]
	proof["check_completed_unchanged"] = r.get("completed") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AchievementCheckCompletionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
