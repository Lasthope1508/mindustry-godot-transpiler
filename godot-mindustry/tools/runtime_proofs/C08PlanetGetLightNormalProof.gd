extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getLightNormal() (N2608):
	# Planet.getLightNormal() (Planet.java:345-347):
	#     public Vec3 getLightNormal(){
	#         return Tmp.v31.set(solarSystem.position).sub(position).nor();
	#     }
	# Pure Vec3 math on two precomputed positions:
	# the normalized direction from the planet
	# position to its solar-system position. Java
	# returns an alias of the static temp Tmp.v31;
	# GD returns a fresh Vector3 value. TRAP (zero):
	# nor() on a zero vector is zero on both sides,
	# so coincident positions give Vector3.ZERO.

	# A diagonal direction normalizes to unit length.
	var diagonal: Vector3 = registry_state.source_planet_get_light_normal_state(Vector3(1, 1, 0), Vector3.ZERO).get("light_normal")
	proof["light_normal_unit_length"] = is_equal_approx(diagonal.length(), 1.0)

	# The direction points from the planet to its
	# solar system: (3, 0, 0) minus (0, 0, 0) is
	# (1, 0, 0) exactly.
	proof["light_normal_points_from_planet_to_sun"] = registry_state.source_planet_get_light_normal_state(Vector3(3, 0, 0), Vector3.ZERO).get("light_normal") == Vector3(1, 0, 0)

	# Coincident positions give the zero vector.
	proof["light_normal_coincident_is_zero"] = registry_state.source_planet_get_light_normal_state(Vector3(1, 2, 3), Vector3(1, 2, 3)).get("light_normal") == Vector3.ZERO

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_planet_get_light_normal_state(Vector3(3, 0, 0), Vector3.ZERO)
	proof["light_normal_returns_one_key_envelope"] = result.size() == 1 and result.has("light_normal")

	# The value is a real Vector3.
	proof["light_normal_returns_vector3"] = typeof(result.get("light_normal")) == TYPE_VECTOR3

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_planet_get_light_normal_state(Vector3(3, 0, 0), Vector3.ZERO)
	proof["light_normal_deterministic"] = again == result

	# A further call agrees as well -- the function
	# keeps no state between calls.
	var third: Dictionary = registry_state.source_planet_get_light_normal_state(Vector3(3, 0, 0), Vector3.ZERO)
	proof["light_normal_stateless_across_calls"] = third == result

	# The result carries the light_normal key.
	proof["light_normal_result_has_light_normal_key"] = result.has("light_normal")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetLightNormalProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
