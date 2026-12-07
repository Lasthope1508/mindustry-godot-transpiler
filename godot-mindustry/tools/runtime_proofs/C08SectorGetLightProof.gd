extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.getLight() (N2608):
	# Sector.getLight() (Sector.java:195-199):
	#     public float getLight(){
	#         Vec3 normal = Tmp.v31.set(tile.v).rotate(Vec3.Y, -planet.getRotation()).nor();
	#         Vec3 light = Tmp.v32.set(planet.solarSystem.position).sub(planet.position).nor();
	#         //lightness in [0, 1]
	#         return (normal.dot(light) + 1f) / 2f;
	#     }
	# The tile direction rotated by the planet
	# rotation, dotted with the direction from the
	# planet to its solar system, remapped from
	# [-1, 1] to [0, 1]. The frame carries the tile
	# vector, the precomputed planet rotation (in
	# DEGREES) and both positions -- never the live
	# Sector or Planet.
	# TRAP (degrees, not radians): arc Vec3.rotate
	# takes DEGREES and Planet.getRotation() returns
	# degrees, while GDScript Vector3.rotated takes
	# RADIANS -- the GD port converts with
	# deg_to_rad. The 90-degree case below pins
	# degrees: degrees give light 1.0, radians
	# would give ~0.947.

	# Aligned normal and light give 1.0 exactly.
	proof["light_aligned_is_one"] = registry_state.source_sector_get_light_state(Vector3(0, 1, 0), 0.0, Vector3(0, 1, 0), Vector3.ZERO).get("light") == 1.0

	# Opposite normal and light give 0.0 exactly.
	proof["light_opposite_is_zero"] = registry_state.source_sector_get_light_state(Vector3(0, 1, 0), 0.0, Vector3(0, -1, 0), Vector3.ZERO).get("light") == 0.0

	# A 90-degree rotation moves (1, 0, 0) to
	# (0, 0, 1): with the light along (0, 0, 1)
	# the dot is 1. Rotating by -90 RADIANS instead
	# would give ~0.947, so this pins degrees.
	var rotated_90: float = registry_state.source_sector_get_light_state(Vector3(1, 0, 0), 90.0, Vector3(0, 0, 1), Vector3.ZERO).get("light")
	proof["light_rotation_90_degrees"] = absf(rotated_90 - 1.0) < 0.0001

	# A 180-degree rotation flips (1, 0, 0) to
	# (-1, 0, 0): with the light along (1, 0, 0)
	# the dot is -1 and the light is 0.
	var rotated_180: float = registry_state.source_sector_get_light_state(Vector3(1, 0, 0), 180.0, Vector3(1, 0, 0), Vector3.ZERO).get("light")
	proof["light_rotation_180_degrees"] = absf(rotated_180 - 0.0) < 0.0001

	# Zero vectors give the 0.5 midpoint: nor() on
	# zero is zero on both sides, so the dot is 0.
	proof["light_zero_vectors_is_half"] = registry_state.source_sector_get_light_state(Vector3.ZERO, 0.0, Vector3(1, 2, 3), Vector3(1, 2, 3)).get("light") == 0.5

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_sector_get_light_state(Vector3(0, 1, 0), 0.0, Vector3(0, 1, 0), Vector3.ZERO)
	proof["light_returns_one_key_envelope"] = result.size() == 1 and result.has("light")

	# The value is a real float, not an int.
	proof["light_returns_float_not_int"] = typeof(result.get("light")) == TYPE_FLOAT

	# The result carries the light key.
	proof["light_result_has_light_key"] = result.has("light")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorGetLightProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
