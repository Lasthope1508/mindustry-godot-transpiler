extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeStrings(Writes, String[]) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_strings_state(false, ["x", null])
	var many: Array = []
	many.resize(200)
	many.fill("s")
	var many_ops: Array = state.source_type_io_write_strings_state(false, many).get("ops")
	proof["type_io_write_strings_case_a"] = state.source_type_io_write_strings_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_strings_case_b"] = result.get("ops") == [["b", 2], ["b", 1], ["str", "x"], ["b", 0]] and result.get("throws") == false
	proof["type_io_write_strings_case_c"] = state.source_type_io_write_strings_state(false, []).get("ops") == [["b", 0]]
	proof["type_io_write_strings_case_d"] = state.source_type_io_write_strings_state(false, [""]).get("ops") == [["b", 1], ["b", 1], ["str", ""]]
	proof["type_io_write_strings_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_strings_deterministic"] = state.source_type_io_write_strings_state(false, ["x", null]) == result
	proof["type_io_write_strings_stateless"] = state.source_type_io_write_strings_state(false, ["x", null]) == result
	proof["type_io_write_strings_case_e"] = many_ops[0] == ["b", -56] and many_ops.size() == 401

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStringsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
