extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.getBuildTime() (N2661):
	# UnitType.java:1317-1320. Frame: the accumulated
	# buildTime arrives precomputed; GD returns it.
	var result: Dictionary = state.source_unit_type_get_build_time_state(125.5)
	proof["get_build_time_returns_precomputed"] = result.get("build_time") == 125.5
	var zero: Dictionary = state.source_unit_type_get_build_time_state(0.0)
	proof["get_build_time_zero"] = zero.get("build_time") == 0.0
	var fractional: Dictionary = state.source_unit_type_get_build_time_state(12.75)
	proof["get_build_time_fractional"] = fractional.get("build_time") == 12.75
	var large: Dictionary = state.source_unit_type_get_build_time_state(100000.0)
	proof["get_build_time_large_value"] = large.get("build_time") == 100000.0
	proof["get_build_time_envelope_keys_exact"] = result.keys() == ["build_time"]
	var again: Dictionary = state.source_unit_type_get_build_time_state(125.5)
	proof["get_build_time_deterministic"] = again == result
	var third: Dictionary = state.source_unit_type_get_build_time_state(125.5)
	proof["get_build_time_stateless_across_calls"] = third == result
	proof["get_build_time_result_is_float"] = typeof(result.get("build_time")) == TYPE_FLOAT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeGetBuildTimeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
