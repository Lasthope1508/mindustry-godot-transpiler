extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeAction (N2711, TypeIO.java:1020-1022):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_action_state(false, 2)
	proof["type_io_write_action_case_a"] = state.source_type_io_write_action_state(false, 2).get("ops") == [["b", 2]]
	proof["type_io_write_action_case_b"] = state.source_type_io_write_action_state(false, 200).get("ops") == [["b", -56]]
	proof["type_io_write_action_case_c"] = state.source_type_io_write_action_state(false, 128).get("ops") == [["b", -128]]
	proof["type_io_write_action_case_d"] = state.source_type_io_write_action_state(true, 0).get("throws") == true and state.source_type_io_write_action_state(true, 0).get("ops") == []
	proof["type_io_write_action_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_action_deterministic"] = state.source_type_io_write_action_state(false, 2) == result
	proof["type_io_write_action_stateless"] = state.source_type_io_write_action_state(false, 2) == result
	proof["type_io_write_action_case_e"] = state.source_type_io_write_action_state(false, 2).get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteActionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
