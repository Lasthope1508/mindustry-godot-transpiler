extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "rhyolite", "rhyolite-wall", "crater-wall", true, 0.13, 14.0, 0.0, 0.0)
	proof["rhyolite_chance_crater"] = r.get("floor") == "rhyolite-crater" and r.get("chance_checked") == true
	var r2: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "rhyolite", "rhyolite-wall", "crater-wall", false, 0.13, 14.0, 0.0, 0.0)
	proof["rhyolite_no_chance"] = r2.get("floor") == "rhyolite" and r2.get("block") == "rhyolite-wall"
	var r3: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "regolith", "regolith-wall", "crater-wall", true, 0.13, 14.0, 0.0, 0.0)
	proof["non_rhyolite_chance_unchecked"] = r3.get("floor") == "regolith" and r3.get("chance_checked") == false
	var r4: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "regolith", "regolith-wall", "crater-wall", false, 0.13, 14.0, 0.13, 0.0)
	var r5: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "regolith", "regolith-wall", "crater-wall", false, 0.13, 14.0, 0.130001, 0.0)
	proof["air_strict_threshold"] = r4.get("block") == "regolith-wall" and r5.get("block") == "air"
	var r6: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "regolith", "regolith-wall", "crater-wall", false, 0.13, 14.0, 0.0, 0.61)
	proof["carbon_overrides_floor_not_block"] = r6.get("floor") == "carbon-stone" and r6.get("block") == "regolith-wall"
	var r7: Dictionary = state.source_erekir_planet_generator_gen_tile_state(2, Vector3(1, 2, 3), "regolith", "regolith-wall", "crater-wall", false, 0.13, 14.0, 0.0, 0.6)
	proof["carbon_strict"] = r7.get("floor") == "regolith"
	proof["ops_params"] = r.get("ops")[1] == ["chance", 0.01] and r.get("ops")[2][1] == 3 and r.get("ops")[2][5] == 2 and r.get("ops")[2][6] == 14.0 and r.get("ops")[3][1] == 4 and r.get("ops")[3][3] == 6.0 and r.get("ops")[3][5] == 3 and r.get("ops")[3][6] == 6.0
	proof["wall_from_final_floor"] = r.get("block") == "crater-wall"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ErekirPlanetGeneratorGenTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
