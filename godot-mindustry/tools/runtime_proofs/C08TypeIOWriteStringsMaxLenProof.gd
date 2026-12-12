extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeStrings(Writes, String[], int) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_strings_max_len_state(false, ["a", null, "c"], 12)
	var many: Array = []
	for i in range(200):
		many.append("s" + str(i))
	var many_ops: Array = state.source_type_io_write_strings_max_len_state(false, many, 200).get("ops")
	var capped: Array = state.source_type_io_write_strings_max_len_state(false, many, 12).get("ops")
	proof["type_io_write_strings_max_len_case_a"] = state.source_type_io_write_strings_max_len_state(true, [], 12) == {"ops": [], "throws": true}
	proof["type_io_write_strings_max_len_case_b"] = result.get("ops") == [["b", 3], ["b", 1], ["str", "a"], ["b", 0], ["b", 1], ["str", "c"]] and result.get("throws") == false
	proof["type_io_write_strings_max_len_case_c"] = capped[0] == ["b", 12] and capped.size() == 25 and capped[24] == ["str", "s11"]
	proof["type_io_write_strings_max_len_case_d"] = state.source_type_io_write_strings_max_len_state(false, ["a"], 0).get("ops") == [["b", 0]] and state.source_type_io_write_strings_max_len_state(false, ["a"], -3).get("ops") == [["b", -3]]
	proof["type_io_write_strings_max_len_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_strings_max_len_deterministic"] = state.source_type_io_write_strings_max_len_state(false, ["a", null, "c"], 12) == result
	proof["type_io_write_strings_max_len_stateless"] = state.source_type_io_write_strings_max_len_state(false, ["a", null, "c"], 12) == result
	proof["type_io_write_strings_max_len_case_e"] = many_ops[0] == ["b", -56] and many_ops.size() == 401

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStringsMaxLenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
