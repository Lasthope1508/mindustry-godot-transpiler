extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_rnoise_octaves_state(41, 3.9, 7.1, 4, 4.0, 0.5, 2.0, 0.25)
	proof["rnoise_octaves_value"] = r.get("value") == 0.5
	proof["rnoise_octaves_seed_plus1"] = r.get("effective_seed") == 42
	proof["rnoise_octaves_octaves_passthrough"] = r.get("octaves") == 4
	proof["rnoise_octaves_falloff_passthrough"] = r.get("falloff") == 0.5
	proof["rnoise_octaves_truncates"] = r.get("sample_x") == 3 and r.get("sample_y") == 7 and state.source_generate_filter_rnoise_octaves_state(0, -1.9, -0.5, 1, 1.0, 1.0, 1.0, 1.0).get("sample_x") == -1
	proof["rnoise_octaves_frequency"] = r.get("frequency") == 0.25
	proof["rnoise_octaves_seed_wrap"] = state.source_generate_filter_rnoise_octaves_state(2147483647, 0.0, 0.0, 1, 1.0, 1.0, 1.0, 1.0).get("effective_seed") == -2147483648
	proof["rnoise_octaves_keys"] = r.keys() == ["value", "effective_seed", "octaves", "falloff", "frequency", "sample_x", "sample_y"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterRnoiseOctavesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
