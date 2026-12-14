extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}


	var sector: Dictionary = {"id": 12}
	var result: Dictionary = state.source_planet_generator_on_sector_captured_state(sector)
	proof["planet_generator_on_sector_captured_empty_ops"] = result.get("ops").is_empty()
	proof["planet_generator_on_sector_captured_sector_identity"] = is_same(result.get("sector"), sector)
	var null_result: Dictionary = state.source_planet_generator_on_sector_captured_state(null)
	proof["planet_generator_on_sector_captured_null_sector"] = null_result.get("sector") == null and null_result.get("ops").is_empty()
	var again: Dictionary = state.source_planet_generator_on_sector_captured_state(sector)
	proof["planet_generator_on_sector_captured_fresh_ops"] = not is_same(result.get("ops"), again.get("ops"))
	proof["planet_generator_on_sector_captured_repeat_same"] = result.get("ops") == again.get("ops") and is_same(again.get("sector"), sector)
	proof["planet_generator_on_sector_captured_no_mutation"] = sector.size() == 1 and sector.get("id") == 12
	proof["planet_generator_on_sector_captured_dict_sector"] = result.get("sector").get("id") == 12
	var string_result: Dictionary = state.source_planet_generator_on_sector_captured_state("sector-9")
	proof["planet_generator_on_sector_captured_string_sector"] = string_result.get("sector") == "sector-9"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorOnSectorCapturedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
