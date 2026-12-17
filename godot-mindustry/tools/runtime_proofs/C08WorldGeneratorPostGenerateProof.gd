extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var tiles: Dictionary = {"width": 8}
	var r: Dictionary = state.source_world_generator_post_generate_state(tiles)
	proof["post_generate_identity"] = is_same(r.get("tiles"), tiles)
	proof["post_generate_ops_empty"] = r.get("ops") == []
	proof["post_generate_null"] = state.source_world_generator_post_generate_state(null).get("tiles") == null and state.source_world_generator_post_generate_state(null).get("ops") == []
	r.get("ops").append("x")
	proof["post_generate_fresh_ops"] = state.source_world_generator_post_generate_state(tiles).get("ops") == []
	proof["post_generate_no_mutation"] = tiles == {"width": 8}
	var other: Dictionary = {"width": 9}
	proof["post_generate_second_identity"] = is_same(state.source_world_generator_post_generate_state(other).get("tiles"), other)
	proof["post_generate_ops_type"] = typeof(r.get("ops")) == TYPE_ARRAY
	proof["post_generate_keys"] = r.keys() == ["ops", "tiles"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldGeneratorPostGenerateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
