extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_noise_input_state(77, 0, 0, 2.0, 3.0, -0.5)
	proof["noise_input_value"] = r.get("value") == -1.5
	proof["noise_input_seed_plain"] = r.get("effective_seed") == 77
	proof["noise_input_octaves_persistence"] = r.get("octaves") == 1.0 and r.get("persistence") == 0.0
	proof["noise_input_frequency"] = r.get("frequency") == 0.5
	proof["noise_input_sample_plus10"] = r.get("sample_x") == 10 and r.get("sample_y") == 10
	proof["noise_input_negative_mag"] = state.source_generate_filter_noise_input_state(1, 1, 1, 1.0, -2.0, 0.25).get("value") == -0.5
	proof["noise_input_zero_scl_inf"] = is_inf(state.source_generate_filter_noise_input_state(1, 0, 0, 0.0, 1.0, 1.0).get("frequency"))
	proof["noise_input_keys"] = r.keys() == ["value", "effective_seed", "octaves", "persistence", "frequency", "sample_x", "sample_y"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterNoiseInputProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
