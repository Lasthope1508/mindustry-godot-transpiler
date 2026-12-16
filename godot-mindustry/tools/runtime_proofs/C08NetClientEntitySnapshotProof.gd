extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_net_client_entity_snapshot_state(2, PackedByteArray([1, 2]), 5000, ["a", "b"], -1, null)
	proof["es_timestamp_set_first"] = r0.get("last_snapshot_timestamp") == 5000 and r0.get("ops")[0] == ["set_last_snapshot_timestamp", 5000]
	proof["es_reads_amount"] = r0.get("read_count") == 2 and r0.get("caught") == false
	var r1: Dictionary = state.source_net_client_entity_snapshot_state(3, PackedByteArray([1]), 6000, ["a", "b", "c"], 1, "boom")
	proof["es_error_caught_logged"] = r1.get("caught") == true and r1.get("ops").has(["log_err", "Error reading entity snapshot", "boom"])
	proof["es_error_stops_loop"] = r1.get("read_count") == 1 and not r1.get("ops").has(["read_sync_entity", "c"])
	var r2: Dictionary = state.source_net_client_entity_snapshot_state(0, PackedByteArray([]), 7000, [], -1, null)
	proof["es_zero_amount_still_timestamp"] = r2.get("last_snapshot_timestamp") == 7000 and r2.get("read_count") == 0 and r2.get("ops").has(["set_bytes", PackedByteArray([])])
	var r3: Dictionary = state.source_net_client_entity_snapshot_state(-2, PackedByteArray([1]), 8000, ["a"], -1, null)
	proof["es_negative_amount_no_reads"] = r3.get("read_count") == 0 and r3.get("last_snapshot_timestamp") == 8000
	var r4: Dictionary = state.source_net_client_entity_snapshot_state(40000, PackedByteArray([1]), 9000, ["a"], -1, null)
	proof["es_amount_short_wrap"] = r4.get("read_count") == 0
	proof["es_ops_order"] = r0.get("ops") == [["set_last_snapshot_timestamp", 5000], ["set_bytes", PackedByteArray([1, 2])], ["read_sync_entity", "a"], ["read_sync_entity", "b"]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientEntitySnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
