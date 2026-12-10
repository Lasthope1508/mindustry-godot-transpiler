extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.addParentOffset(Vec3) (N2657):
	# Planet.java:366-373:
	# public Vec3 addParentOffset(Vec3 in){
	# //planets with no parents are at the center, so they appear at 0,0
	# if(parent == null || Mathf.zero(orbitRadius)){
	# return in;
	# }
	# float angle = getOrbitAngle();
	# return in.add(Angles.trnsx(angle, orbitRadius), 0, Angles.trnsy(angle, orbitRadius));
	# }
	# Frame: the live getOrbitAngle() call is
	# precomputed as orbit_angle (that callee is
	# blocked via the Net.client() twin N804);
	# GD only applies the arc Angles.trnsx /
	# trnsy trig (degrees) on x/z. Trig results
	# are compared with is_equal_approx (GD
	# cos/sin of 90/180 degrees carry float64
	# residue, unlike the exact 0-degree case).

	var result: Dictionary = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 10.0, 0.0)
	proof["add_parent_offset_no_parent"] = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), false, 10.0, 45.0).get("offset") == Vector3(1, 2, 3)
	proof["add_parent_offset_zero_radius"] = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 0.0, 45.0).get("offset") == Vector3(1, 2, 3)
	proof["add_parent_offset_angle_0"] = result.get("offset") == Vector3(11, 2, 3)
	proof["add_parent_offset_angle_180"] = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 10.0, 180.0).get("offset").is_equal_approx(Vector3(-9, 2, 3))
	proof["add_parent_offset_preserves_y"] = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 10.0, 90.0).get("offset").is_equal_approx(Vector3(1, 2, 13))
	proof["add_parent_offset_returns_one_key_envelope"] = result.size() == 1 and result.has("offset")
	var again: Dictionary = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 10.0, 0.0)
	proof["add_parent_offset_deterministic"] = again == result
	var third: Dictionary = state.source_planet_add_parent_offset_state(Vector3(1, 2, 3), true, 10.0, 0.0)
	proof["add_parent_offset_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetAddParentOffsetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
