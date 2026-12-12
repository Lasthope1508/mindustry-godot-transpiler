extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeController(Writes, UnitController) (N2714):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.
	# kind tags the instanceof chain; stance_ids is
	# the precomputed hasStance-filtered list.

	var queue: Array = [{"kind": "building", "pos": 11}, {"kind": "unit", "id": 22}, {"kind": "vec2", "x": 0.5, "y": 0.25}, {"kind": "other"}]
	var result: Dictionary = state.source_type_io_write_controller_state("command", 0, true, 0, false, false, 1.5, -2.5, true, 999, 0, false, 300, queue, [1, 300])
	proof["type_io_write_controller_case_a"] = state.source_type_io_write_controller_state("player", 3000000000, true, 0, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 0], ["i", -1294967296]]
	proof["type_io_write_controller_case_b"] = state.source_type_io_write_controller_state("logic", 0, false, 123, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 3], ["i", 123]] and state.source_type_io_write_controller_state("logic", 0, true, 123, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 2]]
	proof["type_io_write_controller_case_c"] = result.get("ops") == [["b", 9], ["bool", true], ["bool", true], ["f", 1.5], ["f", -2.5], ["b", 1], ["i", 999], ["b", 44], ["b", 4], ["b", 0], ["i", 11], ["b", 1], ["i", 22], ["b", 2], ["f", 0.5], ["f", 0.25], ["b", 3], ["b", 2], ["b", 1], ["b", 44]]
	proof["type_io_write_controller_case_d"] = state.source_type_io_write_controller_state("command", 0, true, 0, true, true, 9.0, 9.0, false, 0, 0, true, 7, [], []).get("ops") == [["b", 9], ["bool", false], ["bool", false], ["b", -1], ["b", 0], ["b", 0]]
	proof["type_io_write_controller_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_controller_deterministic"] = state.source_type_io_write_controller_state("command", 0, true, 0, false, false, 1.5, -2.5, true, 999, 0, false, 300, queue, [1, 300]) == result
	proof["type_io_write_controller_stateless"] = state.source_type_io_write_controller_state("command", 0, true, 0, false, false, 1.5, -2.5, true, 999, 0, false, 300, queue, [1, 300]) == result
	proof["type_io_write_controller_case_e"] = state.source_type_io_write_controller_state("assembler", 0, true, 0, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 5]] and state.source_type_io_write_controller_state("other", 0, true, 0, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 2]] and state.source_type_io_write_controller_state("null", 0, true, 0, true, true, 0.0, 0.0, false, 0, 0, true, 0, [], []).get("ops") == [["b", 2]] and state.source_type_io_write_controller_state("command", 0, true, 0, false, true, 0.0, 0.0, false, 0, 3000000000, false, 1, [], []).get("ops") == [["b", 9], ["bool", true], ["bool", false], ["b", 0], ["i", -1294967296], ["b", 1], ["b", 0], ["b", 0]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteControllerProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
