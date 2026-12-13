extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- PlanetGenerator.beforeSaveWrite(Sector) (N2757, core/src/mindustry/maps/generators/PlanetGenerator.java)
	var sector: Dictionary = {"id": 3}
	var result: Dictionary = state.source_planet_generator_before_save_write_state(sector)
	proof["planet_generator_before_save_write_ops_empty"] = result.get("ops").is_empty()
	proof["planet_generator_before_save_write_sector_identity"] = is_same(result.get("sector"), sector)
	proof["planet_generator_before_save_write_null_sector"] = state.source_planet_generator_before_save_write_state(null).get("sector") == null
	proof["planet_generator_before_save_write_fresh_ops"] = not is_same(result.get("ops"), state.source_planet_generator_before_save_write_state(sector).get("ops"))
	proof["planet_generator_before_save_write_sector_unchanged"] = sector == {"id": 3}
	proof["planet_generator_before_save_write_result_keys"] = result.keys() == ["ops", "sector"]
	proof["planet_generator_before_save_write_ops_type"] = typeof(result.get("ops")) == TYPE_ARRAY
	proof["planet_generator_before_save_write_repeat_empty"] = state.source_planet_generator_before_save_write_state(sector).get("ops").size() == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorBeforeSaveWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
