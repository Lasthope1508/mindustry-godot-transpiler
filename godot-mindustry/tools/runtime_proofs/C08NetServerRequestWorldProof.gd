extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var p: Dictionary = {"p": 1}
	var r1: Dictionary = state.source_net_server_request_world_state(p, true, false, true, false)
	proof["requested_when_ready"] = r1.get("requested") == true
	proof["receiving_cleared"] = r1.get("receiving_assets") == false
	proof["send_op"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "send_world_data"
	proof["guard_not_begun"] = state.source_net_server_request_world_state(p, false, false, true, false).get("requested") == false
	proof["guard_determining"] = state.source_net_server_request_world_state(p, true, true, true, false).get("requested") == false
	proof["guard_not_receiving"] = state.source_net_server_request_world_state(p, true, false, false, false).get("requested") == false
	proof["guard_connected"] = state.source_net_server_request_world_state(p, true, false, true, true).get("requested") == false
	proof["player_identity"] = is_same(r1.get("ops")[0][1], p)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerRequestWorldProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
