extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.researchRequirements() (N2661):
	# UnitType.java:1408-1430. Frame: the memoized
	# cachedRequirements, the precomputed stacks, the
	# researchCostMultiplier and the precomputed super
	# result. Amounts: (int)(amount * 50) then
	# UI.roundAmount -- copper 2 -> 100, lead 1 -> 50,
	# titanium 3 -> 150 -> 100 (truncating round).
	var cached: Array = [{"item": "copper", "amount": 100}]
	var stacks: Array = [
		{"item": "copper", "amount": 2},
		{"item": "lead", "amount": 1},
		{"item": "titanium", "amount": 3},
	]
	var super_reqs: Array = [{"item": "graphite", "amount": 5}]
	var cached_result: Dictionary = state.source_unit_type_research_requirements_state(cached, stacks, 50.0, super_reqs)
	proof["research_requirements_returns_cached_when_present"] = cached_result.get("requirements") == cached and cached_result.get("cached_requirements") == cached
	var computed: Dictionary = state.source_unit_type_research_requirements_state(null, stacks, 50.0, super_reqs)
	var expected: Array = [
		{"item": "copper", "amount": 100},
		{"item": "lead", "amount": 50},
		{"item": "titanium", "amount": 100},
	]
	proof["research_requirements_computes_and_rounds"] = computed.get("requirements") == expected and computed.get("cached_requirements") == expected
	var zero_stacks: Array = [
		{"item": "copper", "amount": 0},
		{"item": "lead", "amount": 2},
	]
	var filtered: Dictionary = state.source_unit_type_research_requirements_state(null, zero_stacks, 50.0, super_reqs)
	proof["research_requirements_filters_zero_amounts"] = filtered.get("requirements") == [{"item": "lead", "amount": 100}]
	var fallback: Dictionary = state.source_unit_type_research_requirements_state(null, null, 50.0, super_reqs)
	proof["research_requirements_falls_back_to_super_when_stacks_null"] = fallback.get("requirements") == super_reqs and fallback.get("cached_requirements") == null
	proof["research_requirements_branch_cached"] = cached_result.get("branch") == "cached"
	proof["research_requirements_branch_computed"] = computed.get("branch") == "computed"
	proof["research_requirements_branch_fallback"] = fallback.get("branch") == "fallback"
	proof["research_requirements_envelope_keys_exact"] = computed.keys() == ["requirements", "cached_requirements", "branch"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeResearchRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
