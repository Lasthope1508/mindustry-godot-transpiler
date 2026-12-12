extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeTraceInfo(Writes, TraceInfo) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_trace_info_state(false, "1.2.3.4", null, "en", true, false, 3, -1, false, ["a"], false, [])
	var capped_ips: Array = []
	for i in range(15):
		capped_ips.append("ip" + str(i))
	var capped: Array = state.source_type_io_write_trace_info_state(false, null, null, null, false, false, 0, 0, false, capped_ips, false, []).get("ops")
	proof["type_io_write_trace_info_case_a"] = state.source_type_io_write_trace_info_state(true, null, null, null, false, false, 0, 0, false, [], false, []) == {"ops": [], "throws": true}
	proof["type_io_write_trace_info_case_b"] = result.get("ops") == [["b", 1], ["str", "1.2.3.4"], ["b", 0], ["b", 1], ["str", "en"], ["b", 1], ["b", 0], ["i", 3], ["i", -1], ["b", 1], ["b", 1], ["str", "a"], ["b", 0]] and result.get("throws") == false
	proof["type_io_write_trace_info_case_c"] = capped[7] == ["b", 12] and capped.size() == 8 + 24 + 1 and capped[capped.size() - 2] == ["str", "ip11"]
	proof["type_io_write_trace_info_case_d"] = state.source_type_io_write_trace_info_state(false, null, null, null, false, true, 0, 0, false, ["x"], true, []) == {"ops": [["b", 0], ["b", 0], ["b", 0], ["b", 0], ["b", 1], ["i", 0], ["i", 0], ["b", 1], ["b", 1], ["str", "x"]], "throws": true}
	proof["type_io_write_trace_info_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_trace_info_deterministic"] = state.source_type_io_write_trace_info_state(false, "1.2.3.4", null, "en", true, false, 3, -1, false, ["a"], false, []) == result
	proof["type_io_write_trace_info_stateless"] = state.source_type_io_write_trace_info_state(false, "1.2.3.4", null, "en", true, false, 3, -1, false, ["a"], false, []) == result
	proof["type_io_write_trace_info_case_e"] = state.source_type_io_write_trace_info_state(false, null, null, null, false, false, 3000000000, 0, true, [], false, []) == {"ops": [["b", 0], ["b", 0], ["b", 0], ["b", 0], ["b", 0], ["i", -1294967296], ["i", 0]], "throws": true}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteTraceInfoProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
