extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _close_f(actual: float, expected: float, eps: float) -> bool:
	return absf(actual - expected) < eps


func _close_v(actual: Vector3, expected: Vector3, eps: float) -> bool:
	return absf(actual.x - expected.x) < eps and absf(actual.y - expected.y) < eps and absf(actual.z - expected.z) < eps


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.makeRect() (N2663): Sector.java:255-282.
	# Frame: precomputed tile corners (unit vectors) +
	# planet radius. Expected values come from an
	# arc-faithful float64 Python reference of the
	# Java math (corners scaled to radius, mean
	# center, plane through corners 0/2/4, top/right
	# projected onto the plane, angle in degrees);
	# GD Vector3 math is float32, so the proof
	# compares with a 0.002 tolerance (0.02 for the
	# angle in degrees). Both cases are tilted so
	# the pre-setLength vectors are 0.09-0.43 long
	# -- never the degenerate coplanar case where
	# center+(0,1,0) projects onto the center.
	var hex_corners: Array = [
		Vector3(0.866025, 0.453154, 0.211309),
		Vector3(0.433013, 0.136190, 0.891040),
		Vector3(-0.433013, 0.136190, 0.891040),
		Vector3(-0.866025, 0.453154, 0.211309),
		Vector3(-0.433013, 0.770118, -0.468422),
		Vector3(0.433013, 0.770118, -0.468422),
	]
	var hex: Dictionary = state.source_sector_make_rect_state(hex_corners, 10.0)
	proof["make_rect_hexagon_radius"] = _close_f(float(hex.get("radius", -1.0)), 8.487049, 0.002)
	proof["make_rect_hexagon_center"] = _close_v(hex.get("center", Vector3.ZERO), Vector3(0.000000, 4.531539, 2.113091), 0.002)
	proof["make_rect_hexagon_top"] = _close_v(hex.get("top", Vector3.ZERO), Vector3(0.000000, 3.586782, -7.691879), 0.002)
	proof["make_rect_hexagon_right"] = _close_v(hex.get("right", Vector3.ZERO), Vector3(-8.482802, 0.113461, -0.243318), 0.002)
	proof["make_rect_hexagon_angle"] = _close_f(float(hex.get("rotation", -1.0)), 150.0, 0.02)
	var pent_corners: Array = [
		Vector3(0.972444, 0.178148, 0.150384),
		Vector3(0.284269, 0.428623, 0.857597),
		Vector3(-0.560426, 0.736067, 0.379641),
		Vector3(-0.394301, 0.675603, -0.622967),
		Vector3(0.553065, 0.330790, -0.764655),
	]
	var pent: Dictionary = state.source_sector_make_rect_state(pent_corners, 7.5)
	proof["make_rect_pentagon_values"] = _close_f(float(pent.get("radius", -1.0)), 6.365287, 0.002) and _close_v(pent.get("center", Vector3.ZERO), Vector3(1.282576, 3.523847, 0.000000), 0.002) and _close_v(pent.get("top", Vector3.ZERO), Vector3(-5.981413, 2.177056, 0.000000), 0.002) and _close_v(pent.get("right", Vector3.ZERO), Vector3(-0.196173, 0.071401, 6.361862), 0.002) and _close_f(float(pent.get("rotation", -1.0)), 98.0, 0.02)
	proof["make_rect_envelope_keys_exact"] = hex.keys() == ["radius", "center", "top", "right", "rotation"]
	var again: Dictionary = state.source_sector_make_rect_state(hex_corners, 10.0)
	proof["make_rect_deterministic"] = again == hex
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorMakeRectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
