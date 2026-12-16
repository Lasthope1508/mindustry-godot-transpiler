extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ex: Dictionary = state.source_type_io_read_unit_container_state(42, 7, "unit_a", "unit_b", false)
	proof["existing_entity_read_sync_only"] = ex.get("ops") == [["read_i", 42], ["read_ub", 7], ["read_sync", "unit_a"]] and ex.get("created") == false and ex.get("added") == false
	var cr: Dictionary = state.source_type_io_read_unit_container_state(42, 7, null, "unit_b", false)
	proof["created_snap_and_add"] = cr.get("ops") == [["read_i", 42], ["read_ub", 7], ["map_get", 7], ["set_id", 42], ["read_sync", "unit_b"], ["snap_sync", "unit_b"], ["add", "unit_b"], ["add_removed_entity", 42]] and cr.get("created") == true and cr.get("added") == true
	var used: Dictionary = state.source_type_io_read_unit_container_state(42, 7, null, "unit_b", true)
	proof["created_used_not_added"] = used.get("created") == true and used.get("added") == false and used.get("ops").size() == 6
	proof["result_always_null"] = ex.get("result") == null and cr.get("result") == null and used.get("result") == null
	proof["map_get_masked_type_id"] = state.source_type_io_read_unit_container_state(1, 200, null, "unit_b", true).get("ops")[2] == ["map_get", 200]
	proof["set_id_before_read_sync"] = cr.get("ops")[3] == ["set_id", 42] and cr.get("ops")[4] == ["read_sync", "unit_b"]
	proof["is_entity_used_not_checked_when_existing"] = ex.get("is_entity_used_checked") == false and cr.get("is_entity_used_checked") == true
	var mn: Dictionary = state.source_type_io_read_unit_container_state(42, 7, null, null, false)
	proof["mapped_null_throws"] = mn.get("throws") == true and mn.get("ops") == [["read_i", 42], ["read_ub", 7], ["map_get", 7]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadUnitContainerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
