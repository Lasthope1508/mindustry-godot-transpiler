extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeIntSeq(Writes, IntSeq) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_int_seq_state(false, 3, [10, -20, 3000000000])
	proof["type_io_write_int_seq_case_a"] = result.get("ops") == [["i", 3], ["i", 10], ["i", -20], ["i", -1294967296]] and result.get("throws") == false
	proof["type_io_write_int_seq_case_b"] = state.source_type_io_write_int_seq_state(false, 1, [10, -20, 30]).get("ops") == [["i", 1], ["i", 10]]
	proof["type_io_write_int_seq_case_c"] = state.source_type_io_write_int_seq_state(true, 0, []) == {"ops": [], "throws": true}
	proof["type_io_write_int_seq_case_d"] = state.source_type_io_write_int_seq_state(false, 3, [10]) == {"ops": [["i", 3], ["i", 10]], "throws": true}
	proof["type_io_write_int_seq_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_int_seq_deterministic"] = state.source_type_io_write_int_seq_state(false, 3, [10, -20, 3000000000]) == result
	proof["type_io_write_int_seq_stateless"] = state.source_type_io_write_int_seq_state(false, 3, [10, -20, 3000000000]) == result
	proof["type_io_write_int_seq_case_e"] = state.source_type_io_write_int_seq_state(false, -3, [10]) == {"ops": [["i", -3]], "throws": false} and state.source_type_io_write_int_seq_state(false, 0, []).get("ops") == [["i", 0]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteIntSeqProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
