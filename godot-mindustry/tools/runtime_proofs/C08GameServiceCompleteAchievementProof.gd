extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var n: Dictionary = {"n": "x"}
	var r1: Dictionary = state.source_game_service_complete_achievement_state(n)
	proof["name_identity"] = is_same(r1.get("name"), n)
	proof["ops_empty"] = r1.get("ops").is_empty()
	proof["null_name_passthrough"] = state.source_game_service_complete_achievement_state(null).get("name") == null
	proof["empty_name_passthrough"] = state.source_game_service_complete_achievement_state("").get("name") == ""
	proof["distinct_names"] = state.source_game_service_complete_achievement_state("a").get("name") == "a" and state.source_game_service_complete_achievement_state("b").get("name") == "b"
	proof["ops_is_array"] = typeof(r1.get("ops")) == TYPE_ARRAY
	proof["result_keys"] = r1.keys().size() == 2 and r1.has("name") and r1.has("ops")
	proof["no_side_effect_ops"] = state.source_game_service_complete_achievement_state("win").get("ops").size() == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceCompleteAchievementProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
