extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.UnitEngine.copy() (N2668):
	# core/src/mindustry/type/UnitType.java:
	#         public UnitEngine copy(){
	# return (UnitEngine)clone();
	# Frame inputs are precomputed (see the register script).

	var result: Dictionary = state.source_unit_engine_copy_state(1.5, -2.5, 3.25, 45.0)
	var again: Dictionary = state.source_unit_engine_copy_state(1.5, -2.5, 3.25, 45.0)
	var _interleaved: Dictionary = state.source_unit_type_get_build_time_state(1.5)
	var third: Dictionary = state.source_unit_engine_copy_state(1.5, -2.5, 3.25, 45.0)
	proof["copy_returns_same_x"] = result.get("x") == 1.5
	proof["copy_returns_same_y"] = result.get("y") == -2.5
	proof["copy_returns_same_radius"] = result.get("radius") == 3.25
	proof["copy_returns_same_rotation"] = result.get("rotation") == 45.0
	proof["copy_returns_four_keys"] = result.size() == 4
	proof["copy_deterministic"] = again == result
	proof["copy_stateless_across_calls"] = third == result
	proof["copy_result_has_all_fields"] = result.has("x") and result.has("y") and result.has("radius") and result.has("rotation")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitEngineCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
