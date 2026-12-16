extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_net_client_read_sync_entity_state(7, 3, "e7", 1, "me", "new", [], null)
	proof["rse_existing_no_snap_no_add"] = r0.get("entity") == "e7" and r0.get("add") == false and r0.get("created") == false and not r0.get("ops").has(["snap_sync", "e7"])
	var r1: Dictionary = state.source_net_client_read_sync_entity_state(1, 3, null, 1, "me", "new", [], null)
	proof["rse_player_self_adds"] = r1.get("entity") == "me" and r1.get("add") == true and r1.get("created") == false and r1.get("removed_ids") == [1]
	var r2: Dictionary = state.source_net_client_read_sync_entity_state(9, -1, null, 1, "me", "new9", [], null)
	proof["rse_created_maps_type_mask"] = r2.get("created") == true and r2.get("ops").has(["map_entity", 255]) and r2.get("entity") == "new9"
	var r3: Dictionary = state.source_net_client_read_sync_entity_state(9, 2, null, 1, "me", "new9", [9], null)
	proof["rse_created_removed_no_add"] = r3.get("add") == false and r3.get("ops").has(["snap_sync", "new9"]) and not r3.get("ops").has(["add", "new9"])
	proof["rse_created_snap_before_add"] = r2.get("ops").find(["snap_sync", "new9"]) < r2.get("ops").find(["add", "new9"]) and r2.get("removed_ids") == [9]
	var r4: Dictionary = state.source_net_client_read_sync_entity_state(9, 2, null, 1, "me", "new9", [], "io")
	proof["rse_read_error_throws_no_add"] = r4.get("throws") == true and r4.get("error") == "io" and not r4.get("ops").has(["snap_sync", "new9"]) and r4.get("removed_ids").is_empty()
	var r5: Dictionary = state.source_net_client_read_sync_entity_state(1, 2, null, 1, "me", "new", [1], null)
	proof["rse_player_self_ignores_removed"] = r5.get("add") == true and r5.get("removed_ids") == [1]
	proof["rse_ops_order"] = r2.get("ops") == [["read_int"], ["read_byte"], ["get_by_id", 9], ["map_entity", 255], ["set_id", "new9", 9], ["read_sync", "new9"], ["snap_sync", "new9"], ["add", "new9"], ["add_removed_entity", 9]]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientReadSyncEntityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
