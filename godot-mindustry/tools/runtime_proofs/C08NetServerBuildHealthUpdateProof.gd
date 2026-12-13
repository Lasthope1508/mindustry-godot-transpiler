extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var b: Dictionary = {"b": 1}
	var r1: Dictionary = state.source_net_server_build_health_update_state(b, 12345)
	proof["pos_passthrough"] = r1.get("pos") == 12345
	proof["add_op"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "build_health_changed_add" and r1.get("ops")[0][1] == 12345
	proof["build_identity"] = is_same(r1.get("build"), b)
	proof["negative_pos"] = state.source_net_server_build_health_update_state(b, -1).get("pos") == -1
	proof["zero_pos"] = state.source_net_server_build_health_update_state(b, 0).get("pos") == 0
	proof["ops_single"] = r1.get("ops").size() == 1
	proof["result_keys"] = r1.keys().size() == 3
	proof["distinct_calls"] = state.source_net_server_build_health_update_state(b, 1).get("pos") != state.source_net_server_build_health_update_state(b, 2).get("pos")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerBuildHealthUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
