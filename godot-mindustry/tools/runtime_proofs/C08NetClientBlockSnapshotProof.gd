extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var e0: Array = [{"pos": 10, "block": 5, "tile": "t10", "build": "b10", "build_block_id": 5, "version": 2}, {"pos": 11, "block": 6, "tile": "t11", "build": "b11", "build_block_id": 6, "version": 1}]
	var r0: Dictionary = state.source_net_client_block_snapshot_state(2, PackedByteArray([1]), e0, -1, null)
	proof["bs_reads_matching"] = r0.get("read_count") == 2 and r0.get("broke") == false and r0.get("ops").has(["build_read_sync", "b10", 2])
	var e1: Array = [{"pos": 10, "block": 5, "tile": null, "build": null, "build_block_id": 5, "version": 2}, {"pos": 11, "block": 6, "tile": "t11", "build": "b11", "build_block_id": 6, "version": 1}]
	var r1: Dictionary = state.source_net_client_block_snapshot_state(2, PackedByteArray([1]), e1, -1, null)
	proof["bs_missing_tile_breaks"] = r1.get("broke") == true and r1.get("read_count") == 0 and r1.get("ops").has(["log_warn", "Missing entity at @. Skipping block snapshot.", null])
	var e2: Array = [{"pos": 10, "block": 5, "tile": "t10", "build": null, "build_block_id": 5, "version": 2}]
	var r2: Dictionary = state.source_net_client_block_snapshot_state(1, PackedByteArray([1]), e2, -1, null)
	proof["bs_missing_build_breaks"] = r2.get("broke") == true and r2.get("ops").has(["log_warn", "Missing entity at @. Skipping block snapshot.", "t10"])
	var e3: Array = [{"pos": 10, "block": 7, "tile": "t10", "build": "b10", "build_block_id": 5, "version": 2}]
	var r3: Dictionary = state.source_net_client_block_snapshot_state(1, PackedByteArray([1]), e3, -1, null)
	proof["bs_mismatch_breaks"] = r3.get("broke") == true and r3.get("ops").has(["log_warn", "Block ID mismatch at @: @ != @. Skipping block snapshot.", "t10", 5, 7])
	var e4: Array = [{"pos": 10, "block": 40000, "tile": "t10", "build": "b10", "build_block_id": -25536, "version": 3}]
	var r4: Dictionary = state.source_net_client_block_snapshot_state(1, PackedByteArray([1]), e4, -1, null)
	proof["bs_block_short_narrow"] = r4.get("read_count") == 1 and r4.get("ops").has(["read_short", -25536])
	var r5: Dictionary = state.source_net_client_block_snapshot_state(2, PackedByteArray([1]), e0, 1, "eof")
	proof["bs_error_caught_bare_log"] = r5.get("caught") == true and r5.get("read_count") == 1 and r5.get("ops").has(["log_err", "eof"])
	var r6: Dictionary = state.source_net_client_block_snapshot_state(0, PackedByteArray([]), [], -1, null)
	proof["bs_zero_amount"] = r6.get("read_count") == 0 and r6.get("ops") == [["set_bytes", PackedByteArray([])]]
	proof["bs_ops_order"] = r0.get("ops") == [["set_bytes", PackedByteArray([1])], ["read_int", 10], ["read_short", 5], ["tile_lookup", 10], ["build_read_sync", "b10", 2], ["read_int", 11], ["read_short", 6], ["tile_lookup", 11], ["build_read_sync", "b11", 1]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientBlockSnapshotProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
