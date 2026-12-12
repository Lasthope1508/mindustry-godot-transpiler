extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_server_debug_status_client_unreliable_state(15, 7, 9)
	proof["unreliable_tag"] = r1.get("reliable") == false and r1.get("tag") == "[UNRELIABLE]"
	proof["all_flags"] = r1.get("disconnected") == true and r1.get("connected") == true and r1.get("added") == true and r1.get("begun_connecting") == true
	var r2: Dictionary = state.source_net_server_debug_status_client_unreliable_state(16, 0, 0)
	proof["high_bits_ignored"] = r2.get("disconnected") == false and r2.get("connected") == false and r2.get("added") == false and r2.get("begun_connecting") == false
	var r3: Dictionary = state.source_net_server_debug_status_client_unreliable_state(8, 1, 2)
	proof["single_flag"] = r3.get("begun_connecting") == true and r3.get("disconnected") == false and r3.get("added") == false
	proof["counters_kept"] = r1.get("last_client_snapshot") == 7 and r1.get("snapshots_sent") == 9
	proof["message_exact"] = r1.get("message") == "[UNRELIABLE] Debug status received. disconnected = true, connected = true, added = true, begunConnecting = true lastClientSnapshot = 7, snapshotsSent = 9"
	var rr: Dictionary = state.source_net_server_debug_status_client_state(15, 7, 9)
	proof["matches_reliable_except_tag"] = rr.get("added") == r1.get("added") and rr.get("tag") != r1.get("tag")
	var r4: Dictionary = state.source_net_server_debug_status_client_unreliable_state(0, 0, 0)
	proof["zero_counters"] = r4.get("last_client_snapshot") == 0 and r4.get("snapshots_sent") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerDebugStatusClientUnreliableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
