extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_basic_generator_noise_octaves_scl_state(1.5, -2.5, 4.0, 0.5, 8.0, 0.25)
	proof["noise_octaves_scl_value"] = r.get("value") == 0.25
	proof["noise_octaves_scl_ops"] = r.get("ops") == [["noise", 1.5, -2.5, 4.0, 0.5, 8.0, 1.0]]
	proof["noise_octaves_scl_mag_one"] = r.get("ops")[0][6] == 1.0
	proof["noise_octaves_scl_fractional_octaves"] = state.source_basic_generator_noise_octaves_scl_state(0.0, 0.0, 2.5, 0.25, 1.0, 0.0).get("ops")[0][3] == 2.5
	proof["noise_octaves_scl_xy_f32"] = state.source_basic_generator_noise_octaves_scl_state(0.1, 0.2, 1.0, 1.0, 1.0, 0.0).get("ops")[0][1] == PackedFloat32Array([0.1])[0]
	proof["noise_octaves_scl_value_f32"] = state.source_basic_generator_noise_octaves_scl_state(0.0, 0.0, 1.0, 1.0, 1.0, 0.1).get("value") == PackedFloat32Array([0.1])[0]
	proof["noise_octaves_scl_negative"] = state.source_basic_generator_noise_octaves_scl_state(0.0, 0.0, 1.0, 1.0, 1.0, -0.75).get("value") == -0.75
	proof["noise_octaves_scl_keys"] = r.keys() == ["value", "ops"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNoiseOctavesSclProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
