extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Planet.updateBaseCoverage() (N2704, core/src/mindustry/type/Planet.java)
	var sectors: Array = [
		{"tile_tiles": [], "generate_enemy_base": false, "has_enemy_base": false, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0},
		{"tile_tiles": [2, 3], "generate_enemy_base": false, "has_enemy_base": false, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0},
		{"tile_tiles": [], "generate_enemy_base": true, "has_enemy_base": false, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0},
		{"tile_tiles": [], "generate_enemy_base": true, "has_enemy_base": true, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0},
	]
	var r: Dictionary = state.source_planet_update_base_coverage_state(sectors)
	proof["planet_update_base_coverage_floor"] = absf(r.get("threats")[0] - 0.3) < 0.000001
	proof["planet_update_base_coverage_neighbours"] = absf(r.get("threats")[1] - 0.56) < 0.000001
	proof["planet_update_base_coverage_own_base"] = absf(r.get("threats")[3] - 0.376) < 0.000001
	var many: Array = [{"tile_tiles": [1, 1, 1, 1, 1, 1], "generate_enemy_base": false, "has_enemy_base": true, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0}, {"tile_tiles": [], "generate_enemy_base": true, "has_enemy_base": false, "preset_present": false, "preset_require_unlock": false, "preset_difficulty": 0.0}]
	proof["planet_update_base_coverage_cap"] = absf(state.source_planet_update_base_coverage_state(many).get("threats")[0] - 1.2) < 0.000001
	var preset: Array = [{"tile_tiles": [], "generate_enemy_base": false, "has_enemy_base": false, "preset_present": true, "preset_require_unlock": true, "preset_difficulty": 15.0}]
	proof["planet_update_base_coverage_preset_difficulty"] = state.source_planet_update_base_coverage_state(preset).get("threats")[0] == 1.0
	var preset_zero: Array = [{"tile_tiles": [], "generate_enemy_base": false, "has_enemy_base": false, "preset_present": true, "preset_require_unlock": false, "preset_difficulty": 0.0}]
	proof["planet_update_base_coverage_preset_zero_difficulty"] = absf(state.source_planet_update_base_coverage_state(preset_zero).get("threats")[0] - 0.3) < 0.000001
	proof["planet_update_base_coverage_result_keys"] = r.size() == 1 and r.get("threats").size() == 4
	proof["planet_update_base_coverage_deterministic"] = state.source_planet_update_base_coverage_state(sectors).get("threats") == r.get("threats")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetUpdateBaseCoverageProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
