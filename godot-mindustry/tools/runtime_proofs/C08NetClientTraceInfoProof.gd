extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player: Dictionary = {"id": 1}
	var info: Dictionary = {"ip": "x"}
	var r1: Dictionary = state.source_net_client_trace_info_state(player, info)
	proof["show_op"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "traces_show"
	var r2: Dictionary = state.source_net_client_trace_info_state(null, info)
	proof["null_player_empty"] = r2.get("ops").is_empty() and r2.get("player") == null
	var r3: Dictionary = state.source_net_client_trace_info_state(player, null)
	proof["null_info_shows"] = r3.get("ops").size() == 1 and r3.get("ops")[0][2] == null
	proof["identity_kept"] = is_same(r1.get("ops")[0][1], player) and is_same(r1.get("ops")[0][2], info)
	proof["player_kept"] = is_same(r1.get("player"), player)
	proof["info_kept"] = is_same(r1.get("info"), info)
	proof["one_op_only"] = r1.get("ops").size() == 1
	var r4: Dictionary = state.source_net_client_trace_info_state(player, info)
	proof["repeat_same"] = r4.get("ops").size() == 1 and is_same(r4.get("ops")[0][1], player)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientTraceInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
