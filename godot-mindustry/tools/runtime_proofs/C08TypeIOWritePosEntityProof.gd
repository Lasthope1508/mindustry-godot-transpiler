extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writePosEntity (N2711, TypeIO.java:432-434):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_pos_entity_state(false, 42)
	proof["type_io_write_pos_entity_case_a"] = state.source_type_io_write_pos_entity_state(true, 0).get("ops") == [["i", -1]]
	proof["type_io_write_pos_entity_case_b"] = state.source_type_io_write_pos_entity_state(false, 42).get("ops") == [["i", 42]]
	proof["type_io_write_pos_entity_case_c"] = state.source_type_io_write_pos_entity_state(false, 3000000000).get("ops") == [["i", -1294967296]]
	proof["type_io_write_pos_entity_case_d"] = state.source_type_io_write_pos_entity_state(false, -5).get("ops") == [["i", -5]]
	proof["type_io_write_pos_entity_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_pos_entity_deterministic"] = state.source_type_io_write_pos_entity_state(false, 42) == result
	proof["type_io_write_pos_entity_stateless"] = state.source_type_io_write_pos_entity_state(false, 42) == result
	proof["type_io_write_pos_entity_case_e"] = state.source_type_io_write_pos_entity_state(true, 0) == state.source_type_io_write_pos_entity_state(false, -1)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWritePosEntityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
