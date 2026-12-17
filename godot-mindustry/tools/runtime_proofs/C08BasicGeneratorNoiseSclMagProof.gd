extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_basic_generator_noise_scl_mag_state(1.5, -2.5, 4.0, 2.0, 0.25)
	proof["noise_scl_mag_value"] = r.get("value") == 0.25
	proof["noise_scl_mag_ops"] = r.get("ops") == [["noise", 1.5, -2.5, 1.0, 1.0, 4.0, 2.0]]
	proof["noise_scl_mag_octaves_falloff_one"] = r.get("ops")[0][3] == 1.0 and r.get("ops")[0][4] == 1.0
	proof["noise_scl_mag_scl_mag_passthrough"] = state.source_basic_generator_noise_scl_mag_state(0.0, 0.0, 0.125, -3.0, 0.0).get("ops")[0][5] == 0.125 and state.source_basic_generator_noise_scl_mag_state(0.0, 0.0, 0.125, -3.0, 0.0).get("ops")[0][6] == -3.0
	proof["noise_scl_mag_xy_f32"] = state.source_basic_generator_noise_scl_mag_state(0.1, 0.2, 1.0, 1.0, 0.0).get("ops")[0][1] == PackedFloat32Array([0.1])[0] and state.source_basic_generator_noise_scl_mag_state(0.1, 0.2, 1.0, 1.0, 0.0).get("ops")[0][2] == PackedFloat32Array([0.2])[0]
	proof["noise_scl_mag_value_f32"] = state.source_basic_generator_noise_scl_mag_state(0.0, 0.0, 1.0, 1.0, 0.1).get("value") == PackedFloat32Array([0.1])[0]
	proof["noise_scl_mag_negative"] = state.source_basic_generator_noise_scl_mag_state(0.0, 0.0, 1.0, 1.0, -0.75).get("value") == -0.75
	proof["noise_scl_mag_keys"] = r.keys() == ["value", "ops"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorNoiseSclMagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
