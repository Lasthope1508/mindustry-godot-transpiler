extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getWorldPosition(Vec3) (N2657):
	# Planet.java:377-382:
	# public Vec3 getWorldPosition(Vec3 in){
	# in.setZero();
	# for(Planet current = this; current != null; current = current.parent){
	# current.addParentOffset(in);
	# }
	# return in;
	# }
	# Frame: the parent chain precomputed as an
	# Array of step dicts (parent_present,
	# orbit_radius, orbit_angle), this planet
	# first; GD zeroes the accumulator and
	# applies the same addParentOffset trig per
	# step. Trig results are compared with
	# is_equal_approx (GD cos/sin of 90/180
	# degrees carry float64 residue).

	var result: Dictionary = state.source_planet_get_world_position_state([{"parent_present": true, "orbit_radius": 10.0, "orbit_angle": 0.0}, {"parent_present": true, "orbit_radius": 5.0, "orbit_angle": 90.0}])
	proof["world_position_empty_chain"] = state.source_planet_get_world_position_state([]).get("world_position") == Vector3.ZERO
	proof["world_position_single_no_parent"] = state.source_planet_get_world_position_state([{"parent_present": false, "orbit_radius": 10.0, "orbit_angle": 0.0}]).get("world_position") == Vector3.ZERO
	proof["world_position_two_step_sum"] = result.get("world_position").is_equal_approx(Vector3(10, 0, 5))
	proof["world_position_zero_radius_skipped"] = state.source_planet_get_world_position_state([{"parent_present": true, "orbit_radius": 0.0, "orbit_angle": 45.0}, {"parent_present": true, "orbit_radius": 4.0, "orbit_angle": 0.0}]).get("world_position") == Vector3(4, 0, 0)
	proof["world_position_angle_180_negative"] = state.source_planet_get_world_position_state([{"parent_present": true, "orbit_radius": 7.0, "orbit_angle": 180.0}]).get("world_position").is_equal_approx(Vector3(-7, 0, 0))
	proof["world_position_returns_one_key_envelope"] = result.size() == 1 and result.has("world_position")
	var again: Dictionary = state.source_planet_get_world_position_state([{"parent_present": true, "orbit_radius": 10.0, "orbit_angle": 0.0}, {"parent_present": true, "orbit_radius": 5.0, "orbit_angle": 90.0}])
	proof["world_position_deterministic"] = again == result
	var third: Dictionary = state.source_planet_get_world_position_state([{"parent_present": true, "orbit_radius": 10.0, "orbit_angle": 0.0}, {"parent_present": true, "orbit_radius": 5.0, "orbit_angle": 90.0}])
	proof["world_position_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetWorldPositionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
