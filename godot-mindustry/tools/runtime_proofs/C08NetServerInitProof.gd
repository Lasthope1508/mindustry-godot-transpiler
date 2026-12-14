extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_net_server_init_state(["alpha", "beta", "alpha"])
	proof["net_server_init_ops"] = r.get("ops") == [["register_client_commands", "alpha"], ["register_client_commands", "beta"], ["register_client_commands", "alpha"]]
	proof["net_server_init_registered"] = r.get("registered") == ["alpha", "beta", "alpha"]
	var r2: Dictionary = state.source_net_server_init_state([])
	proof["net_server_init_empty"] = r2.get("ops") == [] and r2.get("registered") == []
	proof["net_server_init_order_kept"] = r.get("ops", [])[1][1] == "beta"
	proof["net_server_init_keys"] = r.keys() == ["ops", "registered"]
	proof["net_server_init_repeatable"] = state.source_net_server_init_state(["alpha", "beta", "alpha"]).get("ops") == r.get("ops")
	proof["net_server_init_op_count"] = r.get("ops", []).size() == 3
	proof["net_server_init_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerInitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
