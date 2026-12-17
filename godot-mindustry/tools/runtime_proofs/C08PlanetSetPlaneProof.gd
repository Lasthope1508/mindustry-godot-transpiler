extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var result: Dictionary = state.source_planet_set_plane_state(Vector3(1, 0, 0), 1.0, 10.0, Vector3.ZERO, 0.0, Vector3(1, 1, 0))
	var origin: Vector3 = result.get("origin", Vector3.ZERO)
	var face: Vector3 = result.get("face", Vector3.ZERO)
	var right: Vector3 = result.get("right", Vector3.ZERO)
	proof["planet_set_plane_origin_length"] = origin.is_equal_approx(Vector3(10.1, 0, 0))
	proof["planet_set_plane_face_normalized"] = is_equal_approx(face.length(), 1.0)
	proof["planet_set_plane_right_normalized"] = is_equal_approx(right.length(), 1.0)
	var rotated: Dictionary = state.source_planet_set_plane_state(Vector3(1, 0, 0), 1.0, 10.0, Vector3.ZERO, 30.0, Vector3(1, 1, 0))
	proof["planet_set_plane_rotation_negated"] = is_equal_approx(float(rotated.get("rotation", 0.0)), -30.0)
	proof["planet_set_plane_length_offset"] = is_equal_approx(origin.length(), (1.0 + 0.01) * 10.0)
	proof["planet_set_plane_face_value"] = face.is_equal_approx(Vector3(-9, 1, 0).normalized())
	proof["planet_set_plane_single_op"] = result.get("ops", []).size() == 1 and result.get("ops", [[]])[0][0] == "set_plane"
	proof["planet_set_plane_keys"] = result.keys() == ["origin", "face", "right", "ops", "rotation"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetSetPlaneProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
