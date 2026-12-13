extends Node

const state := preload("res://src/game/SourceGameServiceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var n: Dictionary = {"n": "x"}
	var r1: Dictionary = state.source_game_service_set_stat_state(n, 42)
	proof["name_identity"] = is_same(r1.get("name"), n)
	proof["amount_passthrough"] = r1.get("amount") == 42
	proof["negative_amount"] = state.source_game_service_set_stat_state("s", -7).get("amount") == -7
	proof["zero_amount"] = state.source_game_service_set_stat_state("s", 0).get("amount") == 0
	proof["ops_empty"] = r1.get("ops").is_empty()
	proof["null_name_passthrough"] = state.source_game_service_set_stat_state(null, 1).get("name") == null
	proof["large_amount"] = state.source_game_service_set_stat_state("s", 2147483647).get("amount") == 2147483647
	proof["result_keys"] = r1.keys().size() == 3 and r1.has("name") and r1.has("amount") and r1.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GameServiceSetStatProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
