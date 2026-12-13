extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_game_service_store_stats_state()
	var r2: Dictionary = state.source_game_service_store_stats_state()
	proof["ops_empty"] = r1.get("ops").is_empty()
	proof["ops_is_array"] = typeof(r1.get("ops")) == TYPE_ARRAY
	proof["result_keys"] = r1.keys().size() == 1 and r1.has("ops")
	proof["repeat_empty"] = r2.get("ops").is_empty()
	proof["ops_distinct_arrays"] = not is_same(r1.get("ops"), r2.get("ops"))
	proof["no_name_key"] = not r1.has("name")
	proof["dictionary_result"] = typeof(r1) == TYPE_DICTIONARY
	proof["stable"] = r1.get("ops").size() == r2.get("ops").size()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceStoreStatsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
