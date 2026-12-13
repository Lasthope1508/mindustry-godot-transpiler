extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var c1: Dictionary = {"c": 1}
	var c2: Dictionary = {"c": 2}
	var reason: Dictionary = {"r": 1}
	var r1: Dictionary = state.source_net_server_kick_all_state([c1, c2], reason)
	proof["ops_order"] = r1.get("ops").size() == 2 and r1.get("ops")[0][0] == "kick" and r1.get("ops")[1][0] == "kick"
	proof["reason_identity"] = is_same(r1.get("ops")[0][2], reason) and is_same(r1.get("ops")[1][2], reason)
	proof["connection_identity"] = is_same(r1.get("ops")[0][1], c1) and is_same(r1.get("ops")[1][1], c2)
	proof["duplicates_kept"] = state.source_net_server_kick_all_state([c1, c1], reason).get("ops").size() == 2
	proof["empty_no_ops"] = state.source_net_server_kick_all_state([], reason).get("ops").is_empty()
	proof["kicked_count"] = r1.get("kicked") == 2 and state.source_net_server_kick_all_state([], reason).get("kicked") == 0
	proof["single_kick"] = state.source_net_server_kick_all_state([c1], reason).get("kicked") == 1
	proof["result_keys"] = r1.keys().size() == 2 and r1.has("ops") and r1.has("kicked")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerKickAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
