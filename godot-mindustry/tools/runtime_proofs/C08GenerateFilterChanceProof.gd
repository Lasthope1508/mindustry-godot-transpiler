extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_chance_state(10, 1, 2, 0.5)
	proof["chance_value"] = r.get("value") == 0.5
	proof["chance_packed_basic"] = r.get("packed_seed") == 4294967308 and r.get("y_plus_seed") == 12
	proof["chance_seed_in_y_only"] = state.source_generate_filter_chance_state(100, 3, 4, 0.0).get("packed_seed") == 12884901992
	proof["chance_y_wrap"] = state.source_generate_filter_chance_state(1, 0, 2147483647, 0.0).get("y_plus_seed") == -2147483648 and state.source_generate_filter_chance_state(1, 0, 2147483647, 0.0).get("packed_seed") == 2147483648
	proof["chance_negative_x"] = state.source_generate_filter_chance_state(0, -1, 0, 0.0).get("packed_seed") == -4294967296
	proof["chance_negative_y_lowbits"] = state.source_generate_filter_chance_state(0, 0, -1, 0.0).get("packed_seed") == 4294967295
	proof["chance_value_f32"] = state.source_generate_filter_chance_state(0, 0, 0, 0.1).get("value") == PackedFloat32Array([0.1])[0]
	proof["chance_keys"] = r.keys() == ["value", "packed_seed", "y_plus_seed"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterChanceProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
