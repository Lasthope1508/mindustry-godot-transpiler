extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_basic_generator_generate_tiles_state(7, 5, {"seed": 3})
	proof["width_from_tiles"] = r.get("width") == 7
	proof["height_from_tiles"] = r.get("height") == 5
	proof["generate_op"] = r.get("ops")[0] == ["generate"]
	proof["ops_single"] = r.get("ops").size() == 1
	var r2: Dictionary = state.source_basic_generator_generate_tiles_state(7, 5, null)
	proof["params_ignored"] = r2.get("ops") == r.get("ops") and r2.get("width") == 7
	var r3: Dictionary = state.source_basic_generator_generate_tiles_state(0, 0, null)
	proof["zero_dims"] = r3.get("width") == 0 and r3.get("height") == 0 and r3.get("ops") == [["generate"]]
	var r4: Dictionary = state.source_basic_generator_generate_tiles_state(-3, -1, null)
	proof["negative_dims_passthrough"] = r4.get("width") == -3 and r4.get("height") == -1
	proof["fresh_ops"] = not is_same(r.get("ops"), r2.get("ops"))

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorGenerateTilesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
