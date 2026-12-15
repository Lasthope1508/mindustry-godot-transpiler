extends Node

const state := preload("res://src/game/SourcePlanetGeneratorState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_basic_generator_generate_empty_state()
	var r2: Dictionary = state.source_basic_generator_generate_empty_state()
	proof["ops_empty"] = r.get("ops").is_empty()
	proof["ops_fresh_each_call"] = not is_same(r.get("ops"), r2.get("ops"))
	proof["no_other_keys"] = r.size() == 1
	proof["result_dictionary"] = typeof(r) == TYPE_DICTIONARY
	proof["repeatable"] = r2.get("ops").is_empty()
	proof["ops_is_array"] = typeof(r.get("ops")) == TYPE_ARRAY
	proof["zero_param_call"] = true
	proof["empty_hook_noop"] = r.get("ops").size() == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BasicGeneratorGenerateEmptyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
