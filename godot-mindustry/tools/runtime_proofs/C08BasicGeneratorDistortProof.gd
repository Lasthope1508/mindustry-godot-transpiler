extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_basic_generator_distort_state(3, 2, [10, 11, 12, 13, 14, 15], [20, 21, 22, 23, 24, 25], 1.0, 4.0, [2.0, 2.0, 2.0, 2.0, 2.0, 2.0], [2.0, 2.0, 2.0, 2.0, 2.0, 2.0])
	proof["identity"] = r.get("block_id") == [10, 11, 12, 13, 14, 15]
	var r2: Dictionary = state.source_basic_generator_distort_state(3, 2, [10, 11, 12, 13, 14, 15], [20, 21, 22, 23, 24, 25], 1.0, 4.0, [5.9, 2.0, -10.0, 2.0, 2.0, 2.0], [2.0, 2.0, 2.0, 2.0, 2.0, 2.0])
	proof["clamp_high"] = r2.get("block_id")[0] == 12
	proof["clamp_low"] = r2.get("block_id")[2] == 10
	var r3: Dictionary = state.source_basic_generator_distort_state(2, 1, [1, 2], [7, 8], 1.0, 4.0, [3.0, 0.0], [2.0, 2.0])
	proof["snapshot_swap"] = r3.get("block_id") == [2, 1]
	var r4: Dictionary = state.source_basic_generator_distort_state(3, 1, [10, 11, 12], [20, 21, 22], 1.0, 4.0, [2.0, NAN, 2.0], [2.0, 2.0, 2.0])
	proof["nan_cast_zero"] = r4.get("block_id")[1] == 10
	proof["floor_follows_source"] = r2.get("floor_id")[0] == 22 and r3.get("floor_id") == [8, 7]
	proof["visited_order"] = r.get("visited")[0] == [0, 0] and r.get("visited")[1] == [0, 1] and r.get("visited").size() == 6
	var r5: Dictionary = state.source_basic_generator_distort_state(3, 1, [10, 11, 12], [20, 21, 22], 1.0, 0.0, [0.0, 0.0, 0.0], [0.0, 0.0, 0.0])
	proof["mag_half_offset"] = r5.get("block_id") == [10, 11, 12] and r.get("floor_id") == [20, 21, 22, 23, 24, 25]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorDistortProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
