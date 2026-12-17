extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_noise_xy_state(3, 1.5, -2.5, 5.0, 2.0, 4.0, 0.75, 0.25)
	proof["noise_xy_value"] = r.get("value") == 0.5
	proof["noise_xy_seed_plain"] = r.get("effective_seed") == 3
	proof["noise_xy_octaves_persistence"] = r.get("octaves") == 4.0 and r.get("persistence") == 0.75
	proof["noise_xy_frequency"] = r.get("frequency") == PackedFloat32Array([0.2])[0]
	proof["noise_xy_sample_plus10"] = r.get("sample_x") == 11.5 and r.get("sample_y") == 7.5
	proof["noise_xy_fractional_sample"] = state.source_generate_filter_noise_xy_state(3, 0.25, 0.5, 1.0, 1.0, 1.0, 0.0, 1.0).get("sample_x") == 10.25
	proof["noise_xy_negative_sample"] = state.source_generate_filter_noise_xy_state(3, -20.0, -30.0, 1.0, 1.0, 1.0, 0.0, 1.0).get("sample_y") == -20.0
	proof["noise_xy_keys"] = r.keys() == ["value", "effective_seed", "octaves", "persistence", "frequency", "sample_x", "sample_y"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterNoiseXyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
