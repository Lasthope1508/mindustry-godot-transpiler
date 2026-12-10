extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.getFirstRequirements() (N2661):
	# UnitType.java:1400-1405. Frame: the memoized
	# firstRequirements plus the precomputed
	# getRequirements(null, null) result.
	var memo: Array = [{"item": "copper", "amount": 10}]
	var computed: Array = [{"item": "lead", "amount": 5}]
	var result: Dictionary = state.source_unit_type_get_first_requirements_state(memo, computed)
	proof["get_first_requirements_returns_memo_when_present"] = result.get("requirements") == memo
	var fresh: Dictionary = state.source_unit_type_get_first_requirements_state(null, computed)
	proof["get_first_requirements_computes_when_memo_null"] = fresh.get("requirements") == computed and fresh.get("first_requirements") == computed
	var null_result: Dictionary = state.source_unit_type_get_first_requirements_state(null, null)
	proof["get_first_requirements_returns_null_when_computed_null"] = null_result.has("requirements") and null_result.get("requirements") == null and null_result.get("first_requirements") == null
	proof["get_first_requirements_memo_unchanged"] = result.get("first_requirements") == memo
	proof["get_first_requirements_envelope_keys_exact"] = result.keys() == ["requirements", "first_requirements"]
	var again: Dictionary = state.source_unit_type_get_first_requirements_state(memo, computed)
	proof["get_first_requirements_deterministic"] = again == result
	var third: Dictionary = state.source_unit_type_get_first_requirements_state(memo, computed)
	proof["get_first_requirements_stateless_across_calls"] = third == result
	var empty: Dictionary = state.source_unit_type_get_first_requirements_state(null, [])
	proof["get_first_requirements_empty_array"] = empty.get("requirements") == [] and empty.get("first_requirements") == []
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeGetFirstRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
