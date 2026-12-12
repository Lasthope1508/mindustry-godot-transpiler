extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.writeMounts(Writes, WeaponMount[]) (N2731):
	# op-list descriptor write-frame: GD returns the
	# ordered narrowed write ops; no stream in GD.

	var result: Dictionary = state.source_type_io_write_mounts_state(false, [{"is_null": false, "shoot": true, "rotate": false, "aim_x": 1.5, "aim_y": -2.25}, {"is_null": false, "shoot": false, "rotate": true, "aim_x": 0.0, "aim_y": 0.0}])
	var zero := 0.0
	var neg_zero := -zero
	var both: Array = state.source_type_io_write_mounts_state(false, [{"is_null": false, "shoot": true, "rotate": true, "aim_x": 0.1, "aim_y": neg_zero}]).get("ops")
	var many: Array = []
	many.resize(200)
	many.fill({"is_null": false, "shoot": false, "rotate": false, "aim_x": 0.0, "aim_y": 0.0})
	var many_ops: Array = state.source_type_io_write_mounts_state(false, many).get("ops")
	proof["type_io_write_mounts_case_a"] = state.source_type_io_write_mounts_state(true, []) == {"ops": [], "throws": true}
	proof["type_io_write_mounts_case_b"] = result.get("ops") == [["b", 2], ["b", 1], ["f", 1.5], ["f", -2.25], ["b", 2], ["f", 0.0], ["f", 0.0]] and result.get("throws") == false
	proof["type_io_write_mounts_case_c"] = both[0] == ["b", 1] and both[1] == ["b", 3] and both[2] == ["f", PackedFloat32Array([0.1])[0]] and 1.0 / both[3][1] < 0.0
	proof["type_io_write_mounts_case_d"] = state.source_type_io_write_mounts_state(false, []).get("ops") == [["b", 0]] and state.source_type_io_write_mounts_state(false, [{"is_null": false, "shoot": false, "rotate": false, "aim_x": 0.0, "aim_y": 0.0}, {"is_null": true}]) == {"ops": [["b", 2], ["b", 0], ["f", 0.0], ["f", 0.0]], "throws": true}
	proof["type_io_write_mounts_envelope"] = result.size() == 2 and result.has("ops") and result.has("throws")
	proof["type_io_write_mounts_deterministic"] = state.source_type_io_write_mounts_state(false, [{"is_null": false, "shoot": true, "rotate": false, "aim_x": 1.5, "aim_y": -2.25}, {"is_null": false, "shoot": false, "rotate": true, "aim_x": 0.0, "aim_y": 0.0}]) == result
	proof["type_io_write_mounts_stateless"] = state.source_type_io_write_mounts_state(false, [{"is_null": false, "shoot": true, "rotate": false, "aim_x": 1.5, "aim_y": -2.25}, {"is_null": false, "shoot": false, "rotate": true, "aim_x": 0.0, "aim_y": 0.0}]) == result
	proof["type_io_write_mounts_case_e"] = many_ops[0] == ["b", -56] and many_ops.size() == 601

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWriteMountsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
