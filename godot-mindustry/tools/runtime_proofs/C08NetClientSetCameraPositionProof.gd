extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var camera: Dictionary = {"id": 9}
	var r1: Dictionary = state.source_net_client_set_camera_position_state(camera, 40.5, 8.25)
	proof["set_op"] = r1.get("ops").size() == 1 and r1.get("ops")[0][0] == "camera_position_set"
	var r2: Dictionary = state.source_net_client_set_camera_position_state(null, 40.5, 8.25)
	proof["null_camera_empty"] = r2.get("ops").is_empty() and r2.get("camera") == null
	proof["identity_kept"] = is_same(r1.get("ops")[0][1], camera)
	proof["coords_kept"] = r1.get("x") == 40.5 and r1.get("y") == 8.25 and r1.get("ops")[0][2] == 40.5 and r1.get("ops")[0][3] == 8.25
	var r3: Dictionary = state.source_net_client_set_camera_position_state(camera, -1.5, -2.5)
	proof["negative_coords"] = r3.get("x") == -1.5 and r3.get("y") == -2.5
	var r4: Dictionary = state.source_net_client_set_camera_position_state(camera, 0.1, 0.2)
	proof["float32_rounding"] = r4.get("x") == PackedFloat32Array([0.1])[0] and r4.get("x") != 0.1
	proof["camera_kept"] = is_same(r1.get("camera"), camera)
	proof["one_op_only"] = r1.get("ops").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetCameraPositionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
