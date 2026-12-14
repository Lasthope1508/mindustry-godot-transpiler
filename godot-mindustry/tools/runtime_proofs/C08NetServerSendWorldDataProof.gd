extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var player := {"token": "p"}
	var r: Dictionary = state.source_net_server_send_world_data_state(player, "1.5 KB", "bob", "127.0.0.1", "uuid-1")
	var ops: Array = r.get("ops")
	proof["write_first"] = ops[0] == ["write_world", player]
	proof["send_stream_second"] = ops[1][0] == "send_stream"
	proof["stream_kind"] = ops[1][1] == "world_stream"
	proof["debug_third"] = ops[2][0] == "debug"
	proof["debug_format"] = ops[2][1] == "Packed @ of world data to @ (@ / @)"
	proof["debug_args"] = ops[2].slice(2) == ["1.5 KB", "bob", "127.0.0.1", "uuid-1"]
	proof["op_order"] = ops.size() == 3
	proof["player_identity"] = is_same(r.get("player"), player)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerSendWorldDataProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
