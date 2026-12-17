extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var cells: Array = [{"x": 10, "y": 10, "in_bounds": true, "noise": 0.0}, {"x": 11, "y": 10, "in_bounds": false, "noise": -1.0}, {"x": 20, "y": 10, "in_bounds": true, "noise": 0.0}, {"x": 12, "y": 10, "in_bounds": true, "noise": 0.0}]
	var r: Dictionary = state.source_asteroid_generator_asteroid_state(10, 10, 10, [true, true, true, true], cells, 0.46, 1.0)
	proof["asteroid_floor_first_chance"] = r.get("floor") == "ice"
	proof["asteroid_chance_short_circuit"] = r.get("chance_evaluated") == 1 and state.source_asteroid_generator_asteroid_state(10, 10, 10, [false, false, true, true], cells, 0.46, 1.0).get("chance_evaluated") == 3
	var s: Dictionary = state.source_asteroid_generator_asteroid_state(10, 10, 10, [false, false, false, false], cells, 0.46, 1.0)
	proof["asteroid_floor_stone_fallback"] = s.get("floor") == "stone" and s.get("chance_evaluated") == 4
	proof["asteroid_set_inside"] = r.get("ops").has(["set_floor", 10, 10, "ice"]) and r.get("ops").has(["set_floor", 12, 10, "ice"])
	proof["asteroid_skip_out_of_bounds"] = not r.get("ops").has(["set_floor", 11, 10, "ice"])
	proof["asteroid_skip_above_thresh"] = not r.get("ops").has(["set_floor", 20, 10, "ice"]) and r.get("set_count") == 2
	proof["asteroid_strict_thresh"] = state.source_asteroid_generator_asteroid_state(0, 0, 10, [true], [{"x": 10, "y": 0, "in_bounds": true, "noise": 0.0}], 0.46, 1.0).get("set_count") == 0
	proof["asteroid_keys"] = r.keys() == ["floor", "chance_evaluated", "ops", "set_count"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AsteroidGeneratorAsteroidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
