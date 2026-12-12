extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var con: Dictionary = {"id": 5}
	var player: Dictionary = {"con": con, "name": "p"}
	var r1: Dictionary = state.source_net_client_ping_state(player, 123456789)
	proof["call_fired"] = r1.get("throws") == false
	proof["connection_identity"] = is_same(r1.get("connection"), con)
	proof["time_kept"] = r1.get("time") == 123456789
	var r2: Dictionary = state.source_net_client_ping_state(null, 123456789)
	proof["null_player_throws"] = r2.get("throws") == true and r2.get("connection") == null
	var r3: Dictionary = state.source_net_client_ping_state(player, -42)
	proof["negative_time_kept"] = r3.get("time") == -42 and r3.get("throws") == false
	var r4: Dictionary = state.source_net_client_ping_state({"name": "q"}, 7)
	proof["missing_con_null"] = r4.get("throws") == false and r4.get("connection") == null
	proof["player_untouched"] = player.size() == 2 and is_same(player.get("con"), con)
	var r5: Dictionary = state.source_net_client_ping_state(player, 1234567890123)
	proof["large_time_kept"] = r5.get("time") == 1234567890123

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientPingProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
