extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r1: Dictionary = state.source_net_server_debug_status_client_state(15, 7, 9)
	proof["reliable_tag"] = r1.get("reliable") == true and r1.get("tag") == "[RELIABLE]"
	proof["all_flags"] = r1.get("disconnected") == true and r1.get("connected") == true and r1.get("added") == true and r1.get("begun_connecting") == true
	var r2: Dictionary = state.source_net_server_debug_status_client_state(0, 0, 0)
	proof["no_flags"] = r2.get("disconnected") == false and r2.get("connected") == false and r2.get("added") == false and r2.get("begun_connecting") == false
	var r3: Dictionary = state.source_net_server_debug_status_client_state(5, 1, 2)
	proof["mixed_flags"] = r3.get("disconnected") == true and r3.get("connected") == false and r3.get("added") == true and r3.get("begun_connecting") == false
	var r4: Dictionary = state.source_net_server_debug_status_client_state(-1, -3, -4)
	proof["negative_value"] = r4.get("disconnected") == true and r4.get("begun_connecting") == true and r4.get("last_client_snapshot") == -3 and r4.get("snapshots_sent") == -4
	proof["counters_in_message"] = r1.get("message").contains("lastClientSnapshot = 7") and r1.get("message").contains("snapshotsSent = 9")
	proof["message_exact"] = r2.get("message") == "[RELIABLE] Debug status received. disconnected = false, connected = false, added = false, begunConnecting = false lastClientSnapshot = 0, snapshotsSent = 0"
	var ru: Dictionary = state.source_net_server_debug_status_client_unreliable_state(15, 7, 9)
	proof["matches_unreliable_except_tag"] = ru.get("disconnected") == r1.get("disconnected") and ru.get("tag") != r1.get("tag")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetServerDebugStatusClientProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
