extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeStatus(Writes, StatusEntry) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_status_state(false, false, 7, 2.5, false, 2.0, 1.0, 1.0, 1.0, 1.0, 1.0, 5.0)
	proof["type_io_write_status_case_a"] = result.get("ops") == [["s", 7], ["f", 2.5]] and result.get("throws") == false
	proof["type_io_write_status_case_b"] = state.source_type_io_write_status_state(false, false, 7, 2.5, true, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0).get("ops") == [["s", 7], ["f", 2.5], ["b", 0]]
	proof["type_io_write_status_case_c"] = state.source_type_io_write_status_state(false, false, 7, 2.5, true, 1.0, 2.0, 1.0, 1.0, 1.0, 1.0, 0.0).get("ops") == [["s", 7], ["f", 2.5], ["b", 66], ["f", 2.0], ["f", 0.0]]
	proof["type_io_write_status_case_d"] = state.source_type_io_write_status_state(true, false, 7, 2.5, true, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0) == {"ops": [], "throws": true} and state.source_type_io_write_status_state(false, true, 7, 2.5, true, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0) == {"ops": [], "throws": true}
	proof["type_io_write_status_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_status_deterministic"] = state.source_type_io_write_status_state(false, false, 7, 2.5, false, 2.0, 1.0, 1.0, 1.0, 1.0, 1.0, 5.0) == result
	proof["type_io_write_status_stateless"] = state.source_type_io_write_status_state(false, false, 7, 2.5, false, 2.0, 1.0, 1.0, 1.0, 1.0, 1.0, 5.0) == result
	var runtime_zero: float = float(result.get("ops").size()) - float(result.get("ops").size())
	var neg_zero: float = -runtime_zero
	var edge: Dictionary = state.source_type_io_write_status_state(false, false, 40000, 0.1, true, NAN, 1.0, 1.0, 1.0, 1.0, 1.0, neg_zero)
	var edge_ops: Array = edge.get("ops")
	proof["type_io_write_status_case_e"] = edge_ops.size() == 5 and edge_ops[0] == ["s", -25536] and edge_ops[1] == ["f", PackedFloat32Array([0.1])[0]] and edge_ops[2] == ["b", 65] and edge_ops[3][0] == "f" and is_nan(edge_ops[3][1]) and edge_ops[4][0] == "f" and edge_ops[4][1] == 0.0 and 1.0 / edge_ops[4][1] < 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStatusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
