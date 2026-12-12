extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeClientPlans(Writes, ClientBuildPlans) (N2714):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.
	# The config op is a precomputed writeObject
	# descriptor (F1-adjacent); an invalid config
	# writes the writeObject null byte 0.

	var plan_a: Dictionary = {"is_null": false, "breaking": false, "x": 3, "y": 5, "block_is_null": false, "block_id": 7, "block_rotate": true, "rotation": 200, "config_valid": true, "config_ops": [["b", 1], ["i", 42]]}
	var plan_b: Dictionary = {"is_null": false, "breaking": false, "x": 0, "y": 0, "block_is_null": false, "block_id": 2, "block_rotate": false, "rotation": 3, "config_valid": false, "config_ops": [["b", 1], ["i", 9]]}
	var plan_breaking: Dictionary = {"is_null": false, "breaking": true, "x": 1, "y": 1, "block_is_null": false, "block_id": 2, "block_rotate": false, "rotation": 0, "config_valid": false, "config_ops": []}
	var result: Dictionary = state.source_type_io_write_client_plans_state(false, [plan_a])
	proof["type_io_write_client_plans_case_a"] = state.source_type_io_write_client_plans_state(true, [plan_a]) == {"ops": [["s", 0]], "throws": false}
	proof["type_io_write_client_plans_case_b"] = state.source_type_io_write_client_plans_state(false, []) == {"ops": [["s", 0]], "throws": false}
	proof["type_io_write_client_plans_case_c"] = result == {"ops": [["s", 1], ["i", 196613], ["s", 7], ["b", -56], ["b", 1], ["i", 42]], "throws": false}
	proof["type_io_write_client_plans_case_d"] = state.source_type_io_write_client_plans_state(false, [plan_b, plan_breaking]) == {"ops": [["s", 2], ["i", 0], ["s", 2], ["b", 0]], "throws": true}
	proof["type_io_write_client_plans_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_client_plans_deterministic"] = state.source_type_io_write_client_plans_state(false, [plan_a]) == result
	proof["type_io_write_client_plans_stateless"] = state.source_type_io_write_client_plans_state(false, [plan_a]) == result
	var plan_trunc: Dictionary = {"is_null": false, "breaking": false, "x": 40000, "y": -1, "block_is_null": false, "block_id": 40000, "block_rotate": false, "rotation": 0, "config_valid": false, "config_ops": []}
	var plan_null: Dictionary = {"is_null": true}
	var plan_no_block: Dictionary = {"is_null": false, "breaking": false, "x": 1, "y": 2, "block_is_null": true, "block_id": 0, "block_rotate": false, "rotation": 0, "config_valid": false, "config_ops": []}
	proof["type_io_write_client_plans_case_e"] = state.source_type_io_write_client_plans_state(false, [plan_trunc]) == {"ops": [["s", 1], ["i", -1673461761], ["s", -25536], ["b", 0]], "throws": false} and state.source_type_io_write_client_plans_state(false, [plan_null]) == {"ops": [["s", 1]], "throws": true} and state.source_type_io_write_client_plans_state(false, [plan_no_block]) == {"ops": [["s", 1], ["i", 65538]], "throws": true}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteClientPlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
