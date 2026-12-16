extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_write_unit_container_state(false, false, 42, 7)
	proof["id_then_class_byte_order"] = r.get("ops")[0] == ["i", 42] and r.get("ops")[1] == ["b", 7]
	proof["class_id_masked_signed_byte"] = state.source_type_io_write_unit_container_state(false, false, 1, 200).get("ops")[1] == ["b", -56] and state.source_type_io_write_unit_container_state(false, false, 1, 300).get("ops")[1] == ["b", 44]
	proof["before_write_before_write_sync"] = r.get("ops")[2] == ["before_write"] and r.get("ops")[3] == ["write_sync"]
	var cn: Dictionary = state.source_type_io_write_unit_container_state(true, false, 42, 7)
	proof["cont_null_throws_no_ops"] = cn.get("throws") == true and cn.get("ops") == []
	var un: Dictionary = state.source_type_io_write_unit_container_state(false, true, 42, 7)
	proof["unit_null_throws_no_ops"] = un.get("throws") == true and un.get("ops") == []
	proof["id_narrowed_int32"] = state.source_type_io_write_unit_container_state(false, false, 2147483648, 7).get("ops")[0] == ["i", -2147483648]
	proof["class_id_negative_masked"] = state.source_type_io_write_unit_container_state(false, false, 1, -1).get("ops")[1] == ["b", -1]
	proof["ops_exact_shape"] = r.get("ops") == [["i", 42], ["b", 7], ["before_write"], ["write_sync"]] and r.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteUnitContainerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
