extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var normal: Dictionary = state.source_type_io_read_objective_marker_state(2, PackedByteArray([97, 98]), {"k": 1})
	proof["normal_decode"] = normal.get("throws") == false and normal.get("string") == "ab"
	var at: Dictionary = state.source_type_io_read_objective_marker_state(40000, PackedByteArray([97]), "p")
	proof["at_limit_ok"] = at.get("throws") == false and at.get("string") == "a"
	var over: Dictionary = state.source_type_io_read_objective_marker_state(40001, PackedByteArray([]), "p")
	proof["over_limit_throws"] = over.get("throws") == true and over.get("result") == null
	proof["over_limit_message"] = over.get("message") == "Objective marker too long"
	var neg: Dictionary = state.source_type_io_read_objective_marker_state(-1, PackedByteArray([]), "p")
	proof["negative_length_throws"] = neg.get("throws") == true and neg.get("message") == "-1"
	var utf8: Dictionary = state.source_type_io_read_objective_marker_state(2, PackedByteArray([195, 169]), "p")
	proof["utf8_decode"] = utf8.get("string") == "é"
	proof["parsed_echoed"] = normal.get("result") == {"k": 1} and at.get("result") == "p"
	var empty: Dictionary = state.source_type_io_read_objective_marker_state(0, PackedByteArray([]), null)
	proof["empty_ok"] = empty.get("throws") == false and empty.get("string") == "" and empty.get("result") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadObjectiveMarkerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
