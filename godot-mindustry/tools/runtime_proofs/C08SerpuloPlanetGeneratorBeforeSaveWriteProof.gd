extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SerpuloPlanetGenerator.beforeSaveWrite(Sector) (N2757, core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java)
	var sector: Dictionary = {"id": 5}
	var result: Dictionary = state.source_serpulo_planet_generator_before_save_write_state(sector)
	proof["serpulo_before_save_write_single_op"] = result.get("ops").size() == 1
	proof["serpulo_before_save_write_op_name"] = result.get("ops")[0].get("op") == "reload_mesh_async"
	proof["serpulo_before_save_write_sector_identity"] = is_same(result.get("sector"), sector)
	proof["serpulo_before_save_write_null_sector_op"] = state.source_serpulo_planet_generator_before_save_write_state(null).get("ops").size() == 1
	proof["serpulo_before_save_write_op_shape"] = result.get("ops")[0].keys() == ["op"]
	proof["serpulo_before_save_write_fresh_ops"] = not is_same(result.get("ops"), state.source_serpulo_planet_generator_before_save_write_state(sector).get("ops"))
	proof["serpulo_before_save_write_sector_unchanged"] = sector == {"id": 5}
	proof["serpulo_before_save_write_result_keys"] = result.keys() == ["ops", "sector"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorBeforeSaveWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
