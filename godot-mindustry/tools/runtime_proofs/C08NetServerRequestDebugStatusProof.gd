extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var p: Dictionary = {"p": 1}
	var r1: Dictionary = state.source_net_server_request_debug_status_state(p, true, true, true, true, 77, 88)
	proof["flags_all"] = r1.get("flags") == 15
	proof["flags_none"] = state.source_net_server_request_debug_status_state(p, false, false, false, false, 0, 0).get("flags") == 0
	proof["flags_bits"] = state.source_net_server_request_debug_status_state(p, true, false, true, false, 0, 0).get("flags") == 5 and state.source_net_server_request_debug_status_state(p, false, true, false, true, 0, 0).get("flags") == 10
	proof["ops_order"] = r1.get("ops").size() == 2 and r1.get("ops")[0][0] == "debug_status_client" and r1.get("ops")[1][0] == "debug_status_client_unreliable"
	proof["ops_flags_match"] = r1.get("ops")[0][2] == 15 and r1.get("ops")[1][2] == 15
	proof["player_identity"] = is_same(r1.get("ops")[0][1], p) and is_same(r1.get("ops")[1][1], p)
	proof["snapshot_fields"] = r1.get("ops")[0][3] == 77 and r1.get("ops")[0][4] == 88 and r1.get("ops")[1][3] == 77 and r1.get("ops")[1][4] == 88
	proof["result_keys"] = r1.keys().size() == 2 and r1.has("flags") and r1.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerRequestDebugStatusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
