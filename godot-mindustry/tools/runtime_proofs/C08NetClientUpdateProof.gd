extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var s0: Dictionary = {"last_snapshot_timestamp": 1000, "quiet": false, "timeout_time": 0.0}
	var r0: Dictionary = state.source_net_client_update_state(s0, false, true, false, 99999, 100, 1.0, 10.0)
	proof["nu_not_client_noop"] = r0.get("ops").is_empty() and s0.get("quiet") == false
	var s1: Dictionary = {"last_snapshot_timestamp": 1000, "quiet": false, "timeout_time": 0.0}
	var r1: Dictionary = state.source_net_client_update_state(s1, true, true, false, 1050, 100, 1.0, 10.0)
	proof["nu_game_syncs"] = r1.get("ops") == [["sync"]]
	var s2: Dictionary = {"last_snapshot_timestamp": 1000, "quiet": false, "timeout_time": 0.0}
	var r2: Dictionary = state.source_net_client_update_state(s2, true, true, false, 1201, 100, 1.0, 10.0)
	proof["nu_snapshot_timeout_disconnects"] = r2.get("ops").has(["log_err", "Timed out after not received UDP snapshots."]) and r2.get("ops").has(["show_error_message", "@disconnect.snapshottimeout"]) and r2.get("ops").has(["net_disconnect"]) and s2.get("quiet") == true and s2.get("last_snapshot_timestamp") == 0
	var s3: Dictionary = {"last_snapshot_timestamp": 1000, "quiet": false, "timeout_time": 0.0}
	var r3: Dictionary = state.source_net_client_update_state(s3, true, true, false, 1100, 100, 1.0, 10.0)
	proof["nu_timeout_strict_greater"] = r3.get("ops") == [["sync"]] and s3.get("last_snapshot_timestamp") == 1000
	var s4: Dictionary = {"last_snapshot_timestamp": 0, "quiet": false, "timeout_time": 0.0}
	var r4: Dictionary = state.source_net_client_update_state(s4, true, true, false, 999999, 100, 1.0, 10.0)
	proof["nu_zero_timestamp_never_times_out"] = r4.get("ops") == [["sync"]]
	var s5: Dictionary = {"last_snapshot_timestamp": 0, "quiet": false, "timeout_time": 0.0}
	var r5: Dictionary = state.source_net_client_update_state(s5, true, false, false, 100, 100, 1.0, 10.0)
	proof["nu_menu_not_connecting_disconnects"] = r5.get("ops") == [["net_disconnect"]]
	var s6: Dictionary = {"last_snapshot_timestamp": 0, "quiet": false, "timeout_time": 9.5}
	var r6: Dictionary = state.source_net_client_update_state(s6, true, false, true, 100, 100, 1.0, 10.0)
	proof["nu_connecting_data_timeout"] = r6.get("ops").has(["log_err", "Failed to load data!"]) and r6.get("ops").has(["loadfrag_hide"]) and r6.get("ops").has(["show_error_message", "@disconnect.data"]) and s6.get("quiet") == true and s6.get("timeout_time") == 0.0
	var s7: Dictionary = {"last_snapshot_timestamp": 1000, "quiet": false, "timeout_time": 0.0}
	var r7: Dictionary = state.source_net_client_update_state(s7, true, true, true, 99999, 100, 1.0, 10.0)
	proof["nu_connecting_game_no_sync"] = r7.get("ops").is_empty()
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
