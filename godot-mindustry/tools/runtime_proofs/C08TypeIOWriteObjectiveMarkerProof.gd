extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var ascii: Dictionary = state.source_type_io_write_objective_marker_state(false, "ab")
	proof["ascii_ops"] = ascii.get("ops") == [["i", 2], ["bytes", [97, 98]]]
	var utf8: Dictionary = state.source_type_io_write_objective_marker_state(false, "é")
	proof["utf8_signed_bytes"] = utf8.get("ops") == [["i", 2], ["bytes", [-61, -87]]]
	var empty: Dictionary = state.source_type_io_write_objective_marker_state(false, "")
	proof["empty_string_ops"] = empty.get("ops") == [["i", 0], ["bytes", []]]
	proof["length_prefix_int"] = ascii.get("ops")[0] == ["i", 2] and utf8.get("ops")[0][1] == 2
	var nulls: Dictionary = state.source_type_io_write_objective_marker_state(true, "")
	proof["null_string_throws_empty"] = nulls.get("throws") == true and nulls.get("ops") == []
	proof["bytes_op_last"] = ascii.get("ops")[1][0] == "bytes" and ascii.get("ops").size() == 2
	var braces: Dictionary = state.source_type_io_write_objective_marker_state(false, "{}")
	proof["json_braces_ops"] = braces.get("ops") == [["i", 2], ["bytes", [123, 125]]]
	proof["no_throw_normal"] = ascii.get("throws") == false and empty.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteObjectiveMarkerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
