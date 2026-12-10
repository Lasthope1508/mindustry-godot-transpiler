extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.intersect(Ray, float) (N2657):
	# Planet.java:512-515:
	# public @Nullable Vec3 intersect(Ray ray, float radius){
	# boolean found = Intersector3D.intersectRaySphere(ray, position, radius, intersectResult);
	# if(!found) return null;
	# return intersectResult;
	# }
	# Frame: the ray origin/direction (direction
	# precomputed normalized, per the arc doc),
	# the sphere center (position) and the
	# radius; GD replicates arc
	# Intersector3D.intersectRaySphere exactly
	# (extensions/g3d, arc/math/geom/
	# Intersector3D.java:123-136).

	var result: Dictionary = state.source_planet_intersect_state(Vector3(0, 0, -10), Vector3(0, 0, 1), Vector3.ZERO, 5.0)
	proof["intersect_direct_hit"] = result.get("hit") == Vector3(0, 0, -5)
	proof["intersect_miss"] = state.source_planet_intersect_state(Vector3(0, 0, -10), Vector3(0, 1, 0), Vector3.ZERO, 5.0).get("hit") == null
	proof["intersect_behind_ray"] = state.source_planet_intersect_state(Vector3(0, 0, 10), Vector3(0, 0, 1), Vector3.ZERO, 5.0).get("hit") == null
	proof["intersect_tangent"] = state.source_planet_intersect_state(Vector3(5, 0, -10), Vector3(0, 0, 1), Vector3.ZERO, 5.0).get("hit") == Vector3(5, 0, 0)
	proof["intersect_origin_inside_sphere"] = state.source_planet_intersect_state(Vector3.ZERO, Vector3(0, 0, 1), Vector3.ZERO, 5.0).get("hit") == Vector3(0, 0, -5)
	proof["intersect_returns_one_key_envelope"] = result.size() == 1 and result.has("hit")
	var again: Dictionary = state.source_planet_intersect_state(Vector3(0, 0, -10), Vector3(0, 0, 1), Vector3.ZERO, 5.0)
	proof["intersect_deterministic"] = again == result
	var third: Dictionary = state.source_planet_intersect_state(Vector3(0, 0, -10), Vector3(0, 0, 1), Vector3.ZERO, 5.0)
	proof["intersect_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetIntersectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
