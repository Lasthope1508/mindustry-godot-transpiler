extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeAbilities(Writes, Ability[]) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_abilities_state(false, [{"is_null": false, "data": 1.5}, {"is_null": false, "data": -0.25}])
	var many: Array = []
	many.resize(130)
	many.fill({"is_null": false, "data": 0.0})
	var many_ops: Array = state.source_type_io_write_abilities_state(false, many).get("ops")
	proof["type_io_write_abilities_case_a"] = state.source_type_io_write_abilities_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_abilities_case_b"] = result.get("ops") == [["b", 2], ["f", 1.5], ["f", -0.25]] and result.get("throws") == false
	proof["type_io_write_abilities_case_c"] = state.source_type_io_write_abilities_state(false, [{"is_null": false, "data": 0.1}]).get("ops") == [["b", 1], ["f", PackedFloat32Array([0.1])[0]]]
	proof["type_io_write_abilities_case_d"] = state.source_type_io_write_abilities_state(false, []).get("ops") == [["b", 0]] and state.source_type_io_write_abilities_state(false, [{"is_null": false, "data": 2.0}, {"is_null": true}]) == {"ops": [["b", 2], ["f", 2.0]], "throws": true}
	proof["type_io_write_abilities_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_abilities_deterministic"] = state.source_type_io_write_abilities_state(false, [{"is_null": false, "data": 1.5}, {"is_null": false, "data": -0.25}]) == result
	proof["type_io_write_abilities_stateless"] = state.source_type_io_write_abilities_state(false, [{"is_null": false, "data": 1.5}, {"is_null": false, "data": -0.25}]) == result
	proof["type_io_write_abilities_case_e"] = many_ops[0] == ["b", -126] and many_ops.size() == 131

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteAbilitiesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
