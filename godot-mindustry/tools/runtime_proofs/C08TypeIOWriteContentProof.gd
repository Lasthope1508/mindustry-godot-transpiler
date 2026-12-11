extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeContent (N2711, TypeIO.java:1073-1076):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_content_state(false, 1, 7)
	proof["type_io_write_content_case_a"] = state.source_type_io_write_content_state(false, 1, 7).get("ops") == [["b", 1], ["s", 7]]
	proof["type_io_write_content_case_b"] = state.source_type_io_write_content_state(false, 200, 7).get("ops") == [["b", -56], ["s", 7]]
	proof["type_io_write_content_case_c"] = state.source_type_io_write_content_state(false, 1, 40000).get("ops") == [["b", 1], ["s", -25536]]
	proof["type_io_write_content_case_d"] = state.source_type_io_write_content_state(true, 0, 0).get("throws") == true and state.source_type_io_write_content_state(true, 0, 0).get("ops") == []
	proof["type_io_write_content_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_content_deterministic"] = state.source_type_io_write_content_state(false, 1, 7) == result
	proof["type_io_write_content_stateless"] = state.source_type_io_write_content_state(false, 1, 7) == result
	proof["type_io_write_content_case_e"] = state.source_type_io_write_content_state(false, 1, 7).get("ops")[0][0] == "b" and state.source_type_io_write_content_state(false, 1, 7).get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
