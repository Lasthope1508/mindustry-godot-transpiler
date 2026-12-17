extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_noise_input_octaves_state(9, 5, 6, 8.0, 4.0, 3.0, 0.5, 0.125)
	proof["noise_oct_value"] = r.get("value") == 0.5
	proof["noise_oct_seed_plain"] = r.get("effective_seed") == 9
	proof["noise_oct_octaves_persistence"] = r.get("octaves") == 3.0 and r.get("persistence") == 0.5
	proof["noise_oct_frequency"] = r.get("frequency") == 0.125
	proof["noise_oct_sample_plus10"] = r.get("sample_x") == 15 and r.get("sample_y") == 16
	proof["noise_oct_fractional_octaves"] = state.source_generate_filter_noise_input_octaves_state(9, 0, 0, 1.0, 1.0, 2.5, 0.25, 1.0).get("octaves") == 2.5
	proof["noise_oct_zero_noise"] = state.source_generate_filter_noise_input_octaves_state(9, 0, 0, 1.0, 5.0, 3.0, 0.5, 0.0).get("value") == 0.0
	proof["noise_oct_keys"] = r.keys() == ["value", "effective_seed", "octaves", "persistence", "frequency", "sample_x", "sample_y"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterNoiseInputOctavesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
