extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeLiquidStacks(Writes, LiquidStack[]) (N2713):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_liquid_stacks_state(false, [{"is_null": false, "liquid_is_null": false, "liquid_id": 3, "amount": 1.5}, {"is_null": false, "liquid_is_null": true, "liquid_id": 0, "amount": 0.25}])
	proof["type_io_write_liquid_stacks_case_a"] = result.get("ops") == [["s", 2], ["s", 3], ["f", 1.5], ["s", -1], ["f", 0.25]] and result.get("throws") == false
	proof["type_io_write_liquid_stacks_case_b"] = state.source_type_io_write_liquid_stacks_state(false, []).get("ops") == [["s", 0]]
	proof["type_io_write_liquid_stacks_case_c"] = state.source_type_io_write_liquid_stacks_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_liquid_stacks_case_d"] = state.source_type_io_write_liquid_stacks_state(false, [{"is_null": true, "liquid_is_null": false, "liquid_id": 0, "amount": 0.0}]) == {"ops": [["s", 1]], "throws": true}
	proof["type_io_write_liquid_stacks_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_liquid_stacks_deterministic"] = state.source_type_io_write_liquid_stacks_state(false, [{"is_null": false, "liquid_is_null": false, "liquid_id": 3, "amount": 1.5}, {"is_null": false, "liquid_is_null": true, "liquid_id": 0, "amount": 0.25}]) == result
	proof["type_io_write_liquid_stacks_stateless"] = state.source_type_io_write_liquid_stacks_state(false, [{"is_null": false, "liquid_is_null": false, "liquid_id": 3, "amount": 1.5}, {"is_null": false, "liquid_is_null": true, "liquid_id": 0, "amount": 0.25}]) == result
	proof["type_io_write_liquid_stacks_case_e"] = state.source_type_io_write_liquid_stacks_state(false, [{"is_null": false, "liquid_is_null": false, "liquid_id": 40000, "amount": 0.1}]).get("ops") == [["s", 1], ["s", -25536], ["f", PackedFloat32Array([0.1])[0]]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteLiquidStacksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
