extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3(0, 0, 1), "redmat", true, true, true)
	proof["redmat_redweed"] = r.get("floor") == "redmat" and r.get("block") == "redweed" and r.get("redmat_checked") == true and r.get("bluemat_checked") == false
	var r2: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3.ZERO, "redmat", false, true, true)
	proof["redmat_chance_fail_air"] = r2.get("block") == "air"
	var r3: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3.ZERO, "bluemat", true, true, false)
	proof["bluemat_purbush"] = r3.get("block") == "purbush" and r3.get("bluemat_checked") == true and r3.get("redmat_checked") == false
	var r4: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3.ZERO, "bluemat", false, true, true)
	proof["bluemat_yellow_overrides_purbush"] = r4.get("block") == "yellow-coral"
	var r5: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3.ZERO, "bluemat", false, false, false)
	proof["bluemat_both_fail"] = r5.get("block") == "air" and r5.get("ops").size() == 3
	var r6: Dictionary = state.source_tantros_planet_generator_gen_tile_state(1, Vector3.ZERO, "darksand", true, true, true)
	proof["other_floor_no_chance_checked"] = r6.get("block") == "air" and r6.get("redmat_checked") == false and r6.get("bluemat_checked") == false and r6.get("ops").size() == 1
	proof["overlay_air_passthrough"] = r.get("overlay") == "air" and r6.get("overlay") == "air"
	proof["ops_get_block_first"] = r.get("ops")[0] == ["get_block", Vector3(0, 0, 1)] and r.get("ops")[1] == ["chance", 0.1] and r4.get("ops")[1] == ["chance", 0.03] and r4.get("ops")[2] == ["chance", 0.002]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorGenTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
