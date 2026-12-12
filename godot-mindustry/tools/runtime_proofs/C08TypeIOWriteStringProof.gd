extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeString(Writes, String) (N2712):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_string_state(false, "hi")
	proof["type_io_write_string_case_a"] = state.source_type_io_write_string_state(true, "").get("ops") == [["b", 0]]
	proof["type_io_write_string_case_b"] = result.get("ops") == [["b", 1], ["str", "hi"]]
	proof["type_io_write_string_case_c"] = state.source_type_io_write_string_state(false, "").get("ops") == [["b", 1], ["str", ""]]
	proof["type_io_write_string_case_d"] = state.source_type_io_write_string_state(false, "caf\u00e9").get("ops") == [["b", 1], ["str", "caf\u00e9"]]
	proof["type_io_write_string_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_string_deterministic"] = state.source_type_io_write_string_state(false, "hi") == result
	proof["type_io_write_string_stateless"] = state.source_type_io_write_string_state(false, "hi") == result
	proof["type_io_write_string_case_e"] = state.source_type_io_write_string_state(true, "ignored").get("ops") == [["b", 0]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
