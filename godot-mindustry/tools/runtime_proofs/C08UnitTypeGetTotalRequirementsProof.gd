extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.getTotalRequirements() (N2662):
	# UnitType.java:1323-1347. Frame: the memo, the current
	# buildTime, the precomputed getRequirements result, the
	# prev unit + its precomputed total requirements, and the
	# item->cost table arrive precomputed; GD accumulates and
	# sums itself.
	var cached: Dictionary = state.source_unit_type_get_total_requirements_state([{"item": "copper", "amount": 10}], 5.0, null, null, null, {})
	proof["get_total_requirements_cached_memo"] = cached.get("requirements") == [{"item": "copper", "amount": 10}] and cached.get("total_requirements") == [{"item": "copper", "amount": 10}] and cached.get("build_time") == 5.0 and cached.get("branch") == "cached"
	var empty: Dictionary = state.source_unit_type_get_total_requirements_state(null, 2.5, null, null, null, {})
	proof["get_total_requirements_empty_when_no_result"] = empty.get("requirements") == [] and empty.get("total_requirements") == [] and empty.get("build_time") == 2.5 and empty.get("branch") == "empty"
	var computed: Dictionary = state.source_unit_type_get_total_requirements_state(null, 0.0, [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}], null, null, {"copper": 0.5, "lead": 1.0})
	proof["get_total_requirements_accumulates_build_time"] = computed.get("requirements") == [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}] and computed.get("build_time") == 10.0 and computed.get("branch") == "computed"
	var merged: Dictionary = state.source_unit_type_get_total_requirements_state(null, 0.0, [{"item": "copper", "amount": 10}], "dagger", [{"item": "copper", "amount": 4}, {"item": "graphite", "amount": 3}, {"item": "silicon", "amount": 0}], {"copper": 0.5, "graphite": 2.0, "silicon": 1.0})
	proof["get_total_requirements_merges_prev_unit"] = merged.get("requirements") == [{"item": "copper", "amount": 14}, {"item": "graphite", "amount": 3}] and merged.get("build_time") == 13.0 and merged.get("branch") == "computed"
	proof["get_total_requirements_envelope_keys_exact"] = computed.keys() == ["requirements", "total_requirements", "build_time", "branch"]
	var again: Dictionary = state.source_unit_type_get_total_requirements_state(null, 0.0, [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}], null, null, {"copper": 0.5, "lead": 1.0})
	proof["get_total_requirements_deterministic"] = again == computed
	var third: Dictionary = state.source_unit_type_get_total_requirements_state(null, 0.0, [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}], null, null, {"copper": 0.5, "lead": 1.0})
	proof["get_total_requirements_stateless_across_calls"] = third == computed
	proof["get_total_requirements_build_time_is_float"] = typeof(computed.get("build_time")) == TYPE_FLOAT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeGetTotalRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
