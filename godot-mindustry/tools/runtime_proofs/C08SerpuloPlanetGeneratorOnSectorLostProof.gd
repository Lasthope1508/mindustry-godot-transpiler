extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sector: Dictionary = {"id": 3}
	var result: Dictionary = state.source_serpulo_planet_generator_on_sector_lost_state(sector)
	proof["on_sector_lost_reload_op"] = result.get("ops") == [{"op": "reload_mesh_async"}]
	proof["on_sector_lost_sector_identity"] = is_same(result.get("sector"), sector)
	var null_result: Dictionary = state.source_serpulo_planet_generator_on_sector_lost_state(null)
	proof["on_sector_lost_null_sector"] = null_result.get("sector") == null and null_result.get("ops") == [{"op": "reload_mesh_async"}]
	proof["on_sector_lost_single_op"] = result.get("ops").size() == 1
	var again: Dictionary = state.source_serpulo_planet_generator_on_sector_lost_state(sector)
	proof["on_sector_lost_fresh_ops"] = not is_same(result.get("ops"), again.get("ops"))
	proof["on_sector_lost_dict_sector"] = state.source_serpulo_planet_generator_on_sector_lost_state({"id": 9}).get("sector") == {"id": 9}
	proof["on_sector_lost_no_other_ops"] = result.keys().size() == 2
	proof["on_sector_lost_repeat_same"] = again.get("ops") == result.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloPlanetGeneratorOnSectorLostProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
