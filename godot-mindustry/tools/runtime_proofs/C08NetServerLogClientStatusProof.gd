extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_server_log_client_status_state(true, 15, 7, 9)
	proof["reliable_tag"] = r1.get("reliable") == true and r1.get("tag") == "[RELIABLE]"
	var r2: Dictionary = state.source_net_server_log_client_status_state(false, 15, 7, 9)
	proof["unreliable_tag"] = r2.get("reliable") == false and r2.get("tag") == "[UNRELIABLE]"
	var b1: Dictionary = state.source_net_server_log_client_status_state(true, 1, 0, 0)
	var b2: Dictionary = state.source_net_server_log_client_status_state(true, 2, 0, 0)
	var b4: Dictionary = state.source_net_server_log_client_status_state(true, 4, 0, 0)
	var b8: Dictionary = state.source_net_server_log_client_status_state(true, 8, 0, 0)
	proof["each_bit"] = b1.get("disconnected") == true and b1.get("connected") == false and b2.get("connected") == true and b2.get("added") == false and b4.get("added") == true and b4.get("begun_connecting") == false and b8.get("begun_connecting") == true and b8.get("disconnected") == false
	proof["all_bits"] = r1.get("disconnected") == true and r1.get("connected") == true and r1.get("added") == true and r1.get("begun_connecting") == true
	var r3: Dictionary = state.source_net_server_log_client_status_state(true, 0, 0, 0)
	proof["no_bits"] = r3.get("disconnected") == false and r3.get("connected") == false and r3.get("added") == false and r3.get("begun_connecting") == false
	var r4: Dictionary = state.source_net_server_log_client_status_state(true, 240, 0, 0)
	proof["high_bits_ignored"] = r4.get("disconnected") == false and r4.get("begun_connecting") == false
	var r5: Dictionary = state.source_net_server_log_client_status_state(false, -1, -3, -4)
	proof["negative_value"] = r5.get("disconnected") == true and r5.get("connected") == true and r5.get("added") == true and r5.get("begun_connecting") == true and r5.get("last_client_snapshot") == -3
	proof["message_exact"] = r1.get("message") == "[RELIABLE] Debug status received. disconnected = true, connected = true, added = true, begunConnecting = true lastClientSnapshot = 7, snapshotsSent = 9"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerLogClientStatusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
