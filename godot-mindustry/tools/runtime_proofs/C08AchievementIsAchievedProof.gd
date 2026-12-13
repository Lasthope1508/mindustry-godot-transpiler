extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var cached: Dictionary = state.source_achievement_is_achieved_state("kill1kEnemies", true, false)
	proof["is_achieved_cache_true_skips_service"] = cached.get("achieved") == true and cached.get("service_consulted") == false and cached.get("calls") == []
	var svc: Dictionary = state.source_achievement_is_achieved_state("kill1kEnemies", false, true)
	proof["is_achieved_service_true_writes_cache"] = svc.get("achieved") == true and svc.get("completed") == true and svc.get("service_consulted") == true
	var none: Dictionary = state.source_achievement_is_achieved_state("kill1kEnemies", false, false)
	proof["is_achieved_service_false_keeps_cache"] = none.get("achieved") == false and none.get("completed") == false and none.get("service_consulted") == true
	proof["is_achieved_calls_shape"] = svc.get("calls") == [["is_achieved", "kill1kEnemies"]]
	proof["is_achieved_name_echoed"] = svc.get("name") == "kill1kEnemies"
	proof["is_achieved_result_is_bool"] = typeof(svc.get("achieved")) == TYPE_BOOL
	proof["is_achieved_completed_is_bool"] = typeof(svc.get("completed")) == TYPE_BOOL
	proof["is_achieved_deterministic"] = state.source_achievement_is_achieved_state("kill1kEnemies", false, true) == svc

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AchievementIsAchievedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
