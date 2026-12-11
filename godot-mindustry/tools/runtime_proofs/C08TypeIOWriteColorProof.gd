extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeColor (N2711, TypeIO.java:1044-1046):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_color_state(false, 287454020)
	proof["type_io_write_color_case_a"] = state.source_type_io_write_color_state(false, 287454020).get("ops") == [["i", 287454020]]
	proof["type_io_write_color_case_b"] = state.source_type_io_write_color_state(false, -1).get("ops") == [["i", -1]]
	proof["type_io_write_color_case_c"] = state.source_type_io_write_color_state(false, 4294967295).get("ops") == [["i", -1]]
	proof["type_io_write_color_case_d"] = state.source_type_io_write_color_state(true, 0).get("throws") == true and state.source_type_io_write_color_state(true, 0).get("ops") == []
	proof["type_io_write_color_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_color_deterministic"] = state.source_type_io_write_color_state(false, 287454020) == result
	proof["type_io_write_color_stateless"] = state.source_type_io_write_color_state(false, 287454020) == result
	proof["type_io_write_color_case_e"] = state.source_type_io_write_color_state(false, 0).get("ops") == [["i", 0]] and state.source_type_io_write_color_state(false, 0).get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
