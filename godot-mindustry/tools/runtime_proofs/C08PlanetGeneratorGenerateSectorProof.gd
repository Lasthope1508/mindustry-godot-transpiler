extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var sector: Dictionary = {"id": 3}
	var r: Dictionary = state.source_planet_generator_generate_sector_state(sector)
	proof["generate_sector_identity"] = is_same(r.get("sector"), sector)
	proof["generate_sector_ops_empty"] = r.get("ops") == []
	proof["generate_sector_null"] = state.source_planet_generator_generate_sector_state(null).get("sector") == null and state.source_planet_generator_generate_sector_state(null).get("ops") == []
	r.get("ops").append("x")
	proof["generate_sector_fresh_ops"] = state.source_planet_generator_generate_sector_state(sector).get("ops") == []
	proof["generate_sector_no_mutation"] = sector == {"id": 3}
	var other: Dictionary = {"id": 4}
	proof["generate_sector_second_identity"] = is_same(state.source_planet_generator_generate_sector_state(other).get("sector"), other)
	proof["generate_sector_ops_type"] = typeof(r.get("ops")) == TYPE_ARRAY
	proof["generate_sector_keys"] = r.keys() == ["ops", "sector"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetGeneratorGenerateSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
