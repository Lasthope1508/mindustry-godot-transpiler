extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _close(actual: Array, expected: Array) -> bool:
	if actual.size() != expected.size():
		return false
	for i in actual.size():
		if absf(actual[i] - expected[i]) >= 0.000001:
			return false
	return true


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getTransform(Mat3D) (N2675):
	# core/src/mindustry/type/Planet.java:406-408
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Args: position, rotation. The result is the arc Mat3D val
	# array (16 floats, column-major).

	proof["planet_get_transform_identity_at_origin"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, 0.0).get("transform"), [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0])
	proof["planet_get_transform_translation_only"] = _close(state.source_planet_get_transform_state(Vector3(3.0, -2.0, 5.0), 0.0).get("transform"), [1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 3.0, -2.0, 5.0, 1.0])
	proof["planet_get_transform_rotation_90"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, 90.0).get("transform"), [0.0, 0.0, -1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
	proof["planet_get_transform_rotation_180"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, 180.0).get("transform"), [-1.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, -1.0, 0.0, 0.0, 0.0, 0.0, 1.0])
	proof["planet_get_transform_rotation_270"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, 270.0).get("transform"), [0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, -1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])
	proof["planet_get_transform_rotation_45"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, 45.0).get("transform"), [0.707107, 0.0, -0.707107, 0.0, 0.0, 1.0, 0.0, 0.0, 0.707107, 0.0, 0.707107, 0.0, 0.0, 0.0, 0.0, 1.0])
	proof["planet_get_transform_translation_and_rotation"] = _close(state.source_planet_get_transform_state(Vector3(3.0, -2.0, 5.0), 90.0).get("transform"), [0.0, 0.0, -1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 3.0, -2.0, 5.0, 1.0])
	proof["planet_get_transform_negative_rotation"] = _close(state.source_planet_get_transform_state(Vector3.ZERO, -90.0).get("transform"), [0.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0, 0.0, -1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetTransformProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
