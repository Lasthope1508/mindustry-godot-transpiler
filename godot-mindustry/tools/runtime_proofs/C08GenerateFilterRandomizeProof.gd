extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_generate_filter_randomize_state(123456789)
	proof["randomize_sets_seed"] = r.get("seed") == 123456789
	proof["randomize_bound"] = r.get("random_bound") == 999999999
	proof["randomize_zero"] = state.source_generate_filter_randomize_state(0).get("seed") == 0
	proof["randomize_max_inclusive"] = state.source_generate_filter_randomize_state(999999999).get("seed") == 999999999
	proof["randomize_keys"] = r.keys() == ["seed", "random_bound"]
	proof["randomize_replaces"] = state.source_generate_filter_randomize_state(7).get("seed") == 7
	proof["randomize_negative_passthrough"] = state.source_generate_filter_randomize_state(-5).get("seed") == -5
	proof["randomize_idempotent_value"] = state.source_generate_filter_randomize_state(42).get("seed") == state.source_generate_filter_randomize_state(42).get("seed")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateFilterRandomizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
