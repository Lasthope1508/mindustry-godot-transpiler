extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeVecNullable(Writes, Vec2) (N2712):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_vec_nullable_state(false, 1.5, -2.25)
	var null_ops: Array = state.source_type_io_write_vec_nullable_state(true, 0.0, 0.0).get("ops")
	proof["type_io_write_vec_nullable_case_a"] = null_ops.size() == 2 and null_ops[0][0] == "f" and is_nan(null_ops[0][1]) and null_ops[1][0] == "f" and is_nan(null_ops[1][1])
	proof["type_io_write_vec_nullable_case_b"] = result.get("ops") == [["f", 1.5], ["f", -2.25]]
	proof["type_io_write_vec_nullable_case_c"] = state.source_type_io_write_vec_nullable_state(false, 0.1, 0.2).get("ops") == [["f", PackedFloat32Array([0.1])[0]], ["f", PackedFloat32Array([0.2])[0]]]
	proof["type_io_write_vec_nullable_case_d"] = state.source_type_io_write_vec_nullable_state(false, 0.0, 0.0).get("ops") == [["f", 0.0], ["f", 0.0]]
	proof["type_io_write_vec_nullable_envelope"] = result.size() == 1 and result.has("ops") and typeof(result.get("ops")) == TYPE_ARRAY
	proof["type_io_write_vec_nullable_deterministic"] = state.source_type_io_write_vec_nullable_state(false, 1.5, -2.25) == result
	proof["type_io_write_vec_nullable_stateless"] = state.source_type_io_write_vec_nullable_state(false, 1.5, -2.25) == result
	proof["type_io_write_vec_nullable_case_e"] = is_nan(state.source_type_io_write_vec_nullable_state(false, NAN, 1.0).get("ops")[0][1])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteVecNullableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
