extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getOrbitAngle() (N2675):
	# core/src/mindustry/type/Planet.java:350-352
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.
	# Args: orbit_offset, seconds, orbit_time.

	proof["planet_get_orbit_angle_zero"] = state.source_planet_get_orbit_angle_state(0.0, 0.0, 3600.0).get("orbit_angle") == 0.0
	proof["planet_get_orbit_angle_offset_only"] = state.source_planet_get_orbit_angle_state(30.0, 0.0, 3600.0).get("orbit_angle") == 30.0
	proof["planet_get_orbit_angle_seconds_advance"] = state.source_planet_get_orbit_angle_state(30.0, 1800.0, 3600.0).get("orbit_angle") == 210.0
	proof["planet_get_orbit_angle_wraps"] = state.source_planet_get_orbit_angle_state(350.0, 200.0, 3600.0).get("orbit_angle") == 10.0
	proof["planet_get_orbit_angle_exact_360"] = state.source_planet_get_orbit_angle_state(360.0, 0.0, 3600.0).get("orbit_angle") == 0.0
	proof["planet_get_orbit_angle_negative_offset"] = state.source_planet_get_orbit_angle_state(-30.0, 0.0, 3600.0).get("orbit_angle") == -30.0
	proof["planet_get_orbit_angle_negative_seconds"] = state.source_planet_get_orbit_angle_state(10.0, -200.0, 3600.0).get("orbit_angle") == -10.0
	proof["planet_get_orbit_angle_fractional"] = absf(state.source_planet_get_orbit_angle_state(10.5, 90.0, 3600.0).get("orbit_angle") - 19.5) < 0.000001

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetOrbitAngleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
