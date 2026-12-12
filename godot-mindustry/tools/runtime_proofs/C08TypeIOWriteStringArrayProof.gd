extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeStringArray(Writes, String[][]) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_string_array_state(false, [["a", null], []])
	var wide_row: Array = []
	wide_row.resize(130)
	wide_row.fill("s")
	var many: Array = []
	many.resize(200)
	many.fill([])
	var many_ops: Array = state.source_type_io_write_string_array_state(false, many).get("ops")
	proof["type_io_write_string_array_case_a"] = state.source_type_io_write_string_array_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_string_array_case_b"] = result.get("ops") == [["b", 2], ["b", 2], ["b", 1], ["str", "a"], ["b", 0], ["b", 0]] and result.get("throws") == false
	proof["type_io_write_string_array_case_c"] = state.source_type_io_write_string_array_state(false, [["a"], null]) == {"ops": [["b", 2], ["b", 1], ["b", 1], ["str", "a"]], "throws": true} and state.source_type_io_write_string_array_state(false, [wide_row]).get("ops")[1] == ["b", -126]
	proof["type_io_write_string_array_case_d"] = state.source_type_io_write_string_array_state(false, []).get("ops") == [["b", 0]]
	proof["type_io_write_string_array_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_string_array_deterministic"] = state.source_type_io_write_string_array_state(false, [["a", null], []]) == result
	proof["type_io_write_string_array_stateless"] = state.source_type_io_write_string_array_state(false, [["a", null], []]) == result
	proof["type_io_write_string_array_case_e"] = many_ops[0] == ["b", -56] and many_ops.size() == 201

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStringArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
