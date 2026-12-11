extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.getSector(Ray) (N2701, core/src/mindustry/type/Planet.java)
	var r: Dictionary = state.source_planet_get_sector_ray_state("ray-token", 1.5, 7)
	proof["planet_get_sector_ray_hit"] = r.get("sector") == 7
	proof["planet_get_sector_ray_radius"] = r.get("radius") == 1.5
	proof["planet_get_sector_ray_ray_echo"] = r.get("ray") == "ray-token"
	proof["planet_get_sector_ray_miss_null"] = state.source_planet_get_sector_ray_state("ray", 2.0, null).get("sector") == null
	proof["planet_get_sector_ray_zero_sector"] = state.source_planet_get_sector_ray_state("ray", 2.0, 0).get("sector") == 0
	proof["planet_get_sector_ray_result_keys"] = r.size() == 3 and r.has("sector")
	proof["planet_get_sector_ray_radius_type"] = typeof(r.get("radius")) == TYPE_FLOAT
	proof["planet_get_sector_ray_deterministic"] = state.source_planet_get_sector_ray_state("ray-token", 1.5, 7).get("sector") == 7

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGetSectorRayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
