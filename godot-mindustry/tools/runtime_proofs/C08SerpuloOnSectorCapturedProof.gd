extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var sector: Dictionary = {"id": 7}
	var r: Dictionary = state.source_serpulo_on_sector_captured_state(sector)
	proof["reload_mesh_op"] = r.get("ops")[0].get("op") == "reload_mesh_async"
	proof["ops_count_1"] = r.get("ops").size() == 1
	proof["sector_identity"] = is_same(r.get("sector"), sector)
	proof["null_sector_passthrough"] = state.source_serpulo_on_sector_captured_state(null).get("sector") == null
	proof["op_shape_dict"] = typeof(r.get("ops")[0]) == TYPE_DICTIONARY
	var r2: Dictionary = state.source_serpulo_on_sector_captured_state(sector)
	proof["fresh_ops_each_call"] = not is_same(r.get("ops"), r2.get("ops"))
	proof["same_as_on_sector_lost_shape"] = r.get("ops") == state.source_serpulo_planet_generator_on_sector_lost_state(sector).get("ops")
	proof["repeatable"] = r2.get("ops").size() == 1 and is_same(r2.get("sector"), sector)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SerpuloOnSectorCapturedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
