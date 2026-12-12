extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeUnit(Writes, Unit) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_unit_state(false, false, 0, 42)
	proof["type_io_write_unit_case_a"] = state.source_type_io_write_unit_state(true, false, 7, 9).get("ops") == [["b", 0], ["i", 0]]
	proof["type_io_write_unit_case_b"] = state.source_type_io_write_unit_state(false, true, 123456, 9).get("ops") == [["b", 1], ["i", 123456]]
	proof["type_io_write_unit_case_c"] = result.get("ops") == [["b", 2], ["i", 42]]
	proof["type_io_write_unit_case_d"] = state.source_type_io_write_unit_state(false, false, 0, 3000000000).get("ops") == [["b", 2], ["i", -1294967296]]
	proof["type_io_write_unit_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_unit_deterministic"] = state.source_type_io_write_unit_state(false, false, 0, 42) == result
	proof["type_io_write_unit_stateless"] = state.source_type_io_write_unit_state(false, false, 0, 42) == result
	proof["type_io_write_unit_case_e"] = state.source_type_io_write_unit_state(false, true, 3000000000, 9).get("ops") == [["b", 1], ["i", -1294967296]] and state.source_type_io_write_unit_state(true, true, 7, 9).get("ops") == [["b", 0], ["i", 0]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteUnitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
