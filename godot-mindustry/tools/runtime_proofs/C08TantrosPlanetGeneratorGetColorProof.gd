extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var c1 := Color.html("5057a6")
	var c2 := Color.html("272766")
	var r: Dictionary = state.source_tantros_planet_generator_get_color_state(1, Vector3(0.25, -0.5, 0.75), 0.3, c1, c2)
	proof["depth_half"] = absf(r.get("depth") - 0.15) < 0.000001
	var r2: Dictionary = state.source_tantros_planet_generator_get_color_state(1, Vector3.ZERO, 0.29, c1, c2)
	proof["round_truncates_step"] = r2.get("rounded") == 0.0 and r2.get("t") == 0.0
	var r3: Dictionary = state.source_tantros_planet_generator_get_color_state(1, Vector3.ZERO, -0.5, c1, c2)
	proof["negative_depth_truncates_toward_zero"] = absf(r3.get("rounded") + 0.15) < 0.000001 and r3.get("t") == 0.0
	var r4: Dictionary = state.source_tantros_planet_generator_get_color_state(1, Vector3.ZERO, 3.0, c1, c2)
	proof["clamp_t_above_one"] = absf(r4.get("rounded") - 1.5) < 0.000001 and r4.get("t") == 1.0
	var col: Color = r.get("color")
	proof["lerp_color_components"] = absf(col.r - 0.2896079) < 0.00001 and absf(col.g - 0.3129412) < 0.00001 and absf(col.b - 0.6133333) < 0.00001
	proof["alpha_point_eight"] = absf(col.a - 0.8) < 0.000001 and absf(r4.get("color").a - 0.8) < 0.000001
	proof["float_bits_packed"] = r.get("packed") == 0xCC9C4F49
	proof["ops_simplex_params"] = r.get("ops") == [["simplex_noise3d", 1, 2, 0.56, 1.7, 0.25, -0.5, 0.75]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TantrosPlanetGeneratorGetColorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
