extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeBytes(Writes, byte[]) (N2712):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_bytes_state(false, [1, 2, 3])
	var big: Array = []
	big.resize(40000)
	big.fill(1)
	var big_ops: Array = state.source_type_io_write_bytes_state(false, big).get("ops")
	proof["type_io_write_bytes_case_a"] = state.source_type_io_write_bytes_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_bytes_case_b"] = result.get("ops") == [["s", 3], ["bytes", [1, 2, 3]]] and result.get("throws") == false
	proof["type_io_write_bytes_case_c"] = state.source_type_io_write_bytes_state(false, [128, 255, -129]).get("ops") == [["s", 3], ["bytes", [-128, -1, 127]]]
	proof["type_io_write_bytes_case_d"] = state.source_type_io_write_bytes_state(false, []).get("ops") == [["s", 0], ["bytes", []]]
	proof["type_io_write_bytes_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_bytes_deterministic"] = state.source_type_io_write_bytes_state(false, [1, 2, 3]) == result
	proof["type_io_write_bytes_stateless"] = state.source_type_io_write_bytes_state(false, [1, 2, 3]) == result
	proof["type_io_write_bytes_case_e"] = big_ops[0] == ["s", -25536] and big_ops[1][0] == "bytes" and big_ops[1][1].size() == 40000

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteBytesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
