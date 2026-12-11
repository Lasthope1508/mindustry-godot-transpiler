extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- CoreSpawnFilter.options() (N2671):
	# core/src/mindustry/maps/filters/CoreSpawnFilter.java
	# Frame inputs are precomputed (see the register script).

	var result: Dictionary = state.source_core_spawn_filter_options_state()
	var again: Dictionary = state.source_core_spawn_filter_options_state()
	var _interleaved: Dictionary = state.source_clear_filter_options_state("stone", "air", "air")
	var third: Dictionary = state.source_core_spawn_filter_options_state()
	proof["options_is_empty"] = result.get("options", [1]).is_empty()
	proof["options_is_array"] = typeof(result.get("options")) == TYPE_ARRAY
	proof["options_returns_one_key_envelope"] = result.size() == 1 and result.has("options")
	proof["options_deterministic"] = again == result
	proof["options_stateless_across_calls"] = third == result
	proof["options_size_zero"] = result.get("options", [1]).size() == 0
	proof["options_fresh_array_each_call"] = not is_same(result.get("options"), again.get("options"))
	proof["options_result_has_options_key"] = result.has("options")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08CoreSpawnFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
