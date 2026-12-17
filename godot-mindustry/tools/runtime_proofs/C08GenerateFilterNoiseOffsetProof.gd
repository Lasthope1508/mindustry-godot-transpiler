extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_noise_offset_state(100, 5, 3, -7, 4.0, 2.0, 0.25)
	proof["noise_offset_value"] = r.get("value") == 0.5
	proof["noise_offset_effective_seed"] = r.get("effective_seed") == 105
	proof["noise_offset_octaves_persistence"] = r.get("octaves") == 1.0 and r.get("persistence") == 0.0
	proof["noise_offset_frequency"] = r.get("frequency") == 0.25
	proof["noise_offset_sample_plus10"] = r.get("sample_x") == 13 and r.get("sample_y") == 3
	proof["noise_offset_seed_wrap"] = state.source_generate_filter_noise_offset_state(2147483647, 1, 0, 0, 1.0, 1.0, 1.0).get("effective_seed") == -2147483648
	proof["noise_offset_zero_mag"] = state.source_generate_filter_noise_offset_state(0, 0, 0, 0, 1.0, 0.0, 0.75).get("value") == 0.0
	proof["noise_offset_keys"] = r.keys() == ["value", "effective_seed", "octaves", "persistence", "frequency", "sample_x", "sample_y"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterNoiseOffsetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
