extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _close(actual: Vector3, expected: Vector3) -> bool:
	return absf(actual.x - expected.x) < 0.000001 and absf(actual.y - expected.y) < 0.000001 and absf(actual.z - expected.z) < 0.000001


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.lookAt(Sector, Vec3) (N2675):
	# core/src/mindustry/type/Planet.java:692-694
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Args: tile_v, rotation (the GD side rotates by -rotation).

	proof["planet_look_at_zero_rotation"] = _close(state.source_planet_look_at_state(Vector3(1.0, 2.0, 3.0), 0.0).get("look_at"), Vector3(1.0, 2.0, 3.0))
	proof["planet_look_at_rotation_90"] = _close(state.source_planet_look_at_state(Vector3(1.0, 2.0, 0.0), 90.0).get("look_at"), Vector3(0.0, 2.0, 1.0))
	proof["planet_look_at_rotation_180"] = _close(state.source_planet_look_at_state(Vector3(1.0, 2.0, 0.0), 180.0).get("look_at"), Vector3(-1.0, 2.0, 0.0))
	proof["planet_look_at_rotation_270"] = _close(state.source_planet_look_at_state(Vector3(1.0, 2.0, 0.0), 270.0).get("look_at"), Vector3(0.0, 2.0, -1.0))
	proof["planet_look_at_rotation_45"] = _close(state.source_planet_look_at_state(Vector3(1.0, 0.0, 0.0), 45.0).get("look_at"), Vector3(0.707107, 0.0, 0.707107))
	proof["planet_look_at_y_preserved"] = state.source_planet_look_at_state(Vector3(3.0, -4.0, 5.0), 123.0).get("look_at").y == -4.0
	proof["planet_look_at_negative_rotation"] = _close(state.source_planet_look_at_state(Vector3(1.0, 2.0, 0.0), -90.0).get("look_at"), Vector3(0.0, 2.0, -1.0))
	proof["planet_look_at_length_preserved"] = absf(state.source_planet_look_at_state(Vector3(3.0, 4.0, 0.0), 60.0).get("look_at").length() - 5.0) < 0.000001

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetLookAtProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
