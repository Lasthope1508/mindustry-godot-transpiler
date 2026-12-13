extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_achievement_uncomplete_state("kill1kEnemies", true, false)
	proof["uncomplete_cached_clears"] = r.get("completed") == false and r.get("achieved") == true
	var svc: Dictionary = state.source_achievement_uncomplete_state("kill1kEnemies", false, true)
	proof["uncomplete_service_only_clears"] = svc.get("completed") == false and svc.get("achieved") == true and svc.get("calls").size() == 1
	var none: Dictionary = state.source_achievement_uncomplete_state("kill1kEnemies", false, false)
	proof["uncomplete_not_achieved_no_calls"] = none.get("calls") == [] and none.get("achieved") == false
	proof["uncomplete_not_achieved_keeps_cache"] = none.get("completed") == false
	proof["uncomplete_calls_shape"] = r.get("calls") == [["clear_achievement", "kill1kEnemies"]]
	proof["uncomplete_name_echoed"] = r.get("name") == "kill1kEnemies"
	proof["uncomplete_completed_is_bool"] = typeof(r.get("completed")) == TYPE_BOOL
	proof["uncomplete_deterministic"] = state.source_achievement_uncomplete_state("kill1kEnemies", true, false) == r

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AchievementUncompleteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
