extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getSector(Ray, float) (N2724, core/src/mindustry/type/Planet.java)
	var sectors: Array = [{"id": 10, "tile_v": Vector3(1, 0, 0)}, {"id": 11, "tile_v": Vector3(0, 0, 1)}, {"id": 12, "tile_v": Vector3(-1, 0, 0)}]
	var r: Dictionary = state.source_planet_get_sector_ray_radius_state(Vector3(2, 0, 0), Vector3.ZERO, 0.0, 2.0, sectors)
	proof["planet_get_sector_ray_radius_nearest"] = r.get("sector") == 10
	proof["planet_get_sector_ray_radius_miss_null"] = state.source_planet_get_sector_ray_radius_state(null, Vector3.ZERO, 0.0, 2.0, sectors).get("sector") == null
	var tie: Array = [{"id": 20, "tile_v": Vector3(1, 0, 0)}, {"id": 21, "tile_v": Vector3(1, 0, 0)}]
	proof["planet_get_sector_ray_radius_tie_last"] = state.source_planet_get_sector_ray_radius_state(Vector3(2, 0, 0), Vector3.ZERO, 0.0, 2.0, tie).get("sector") == 21
	proof["planet_get_sector_ray_radius_empty_null"] = state.source_planet_get_sector_ray_radius_state(Vector3(2, 0, 0), Vector3.ZERO, 0.0, 2.0, []).get("has_sector") == false
	proof["planet_get_sector_ray_radius_rotation"] = state.source_planet_get_sector_ray_radius_state(Vector3(0, 0, 2), Vector3.ZERO, 90.0, 2.0, sectors).get("sector") == 10
	proof["planet_get_sector_ray_radius_position_sub"] = state.source_planet_get_sector_ray_radius_state(Vector3(5, 0, 0), Vector3(3, 0, 0), 0.0, 2.0, sectors).get("sector") == 10
	var zero: Array = [{"id": 30, "tile_v": Vector3.ZERO}, {"id": 31, "tile_v": Vector3(0, 1, 0)}]
	proof["planet_get_sector_ray_radius_zero_tile"] = state.source_planet_get_sector_ray_radius_state(Vector3(0, 0, 0), Vector3.ZERO, 0.0, 2.0, zero).get("sector") == 30
	proof["planet_get_sector_ray_radius_has_sector_bool"] = typeof(r.get("has_sector")) == TYPE_BOOL and r.get("has_sector") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetSectorRayRadiusProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
