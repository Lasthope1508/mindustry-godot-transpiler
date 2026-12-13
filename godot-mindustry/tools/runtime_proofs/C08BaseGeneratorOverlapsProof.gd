extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- BaseGenerator.overlaps(int, int) (N2749, core/src/mindustry/maps/generators/BaseGenerator.java)
	var tiles: Dictionary = {"3,4": {"always_replace": true}, "5,4": {"always_replace": false}}
	proof["overlaps_missing_tile"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 0, 0, 0.0).get("overlaps") == true and state.source_base_generator_overlaps_state(tiles, 10, 10, 99, 4, 0.0).get("overlaps") == true
	proof["overlaps_not_always_replace"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 5, 4, 0.0).get("overlaps") == true
	proof["overlaps_darkness_positive"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 3, 4, 0.5).get("overlaps") == true
	proof["overlaps_darkness_zero"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 3, 4, 0.0).get("overlaps") == false
	proof["overlaps_darkness_negative"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 3, 4, -1.0).get("overlaps") == false
	proof["overlaps_short_circuit_missing"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 0, 0, 9.0).get("darkness_evaluated") == false
	proof["overlaps_short_circuit_block"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 5, 4, 9.0).get("darkness_evaluated") == false and state.source_base_generator_overlaps_state(tiles, 10, 10, 3, 4, 9.0).get("darkness_evaluated") == true
	proof["overlaps_result_keys"] = state.source_base_generator_overlaps_state(tiles, 10, 10, 3, 4, 0.0).keys() == ["overlaps", "darkness_evaluated"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BaseGeneratorOverlapsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
