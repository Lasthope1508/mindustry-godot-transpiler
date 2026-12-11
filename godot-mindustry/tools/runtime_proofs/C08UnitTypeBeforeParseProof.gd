extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.beforeParse() (N2687, core/src/mindustry/type/UnitType.java)
	var cleared: Dictionary = state.source_unit_type_before_parse_state([{"item": "copper", "amount": 10}], [{"item": "lead", "amount": 5}], [{"item": "sand", "amount": 1}])
	proof["unit_type_before_parse_all_null"] = cleared.get("total_requirements") == null and cleared.get("cached_requirements") == null and cleared.get("first_requirements") == null
	proof["unit_type_before_parse_total_null"] = cleared.has("total_requirements") and cleared.get("total_requirements") == null
	proof["unit_type_before_parse_cached_null"] = cleared.has("cached_requirements") and cleared.get("cached_requirements") == null
	proof["unit_type_before_parse_first_null"] = cleared.has("first_requirements") and cleared.get("first_requirements") == null
	proof["unit_type_before_parse_keys_present"] = cleared.size() == 3
	var already: Dictionary = state.source_unit_type_before_parse_state(null, null, null)
	proof["unit_type_before_parse_already_null"] = already.get("total_requirements") == null and already.size() == 3
	proof["unit_type_before_parse_values_not_arrays"] = typeof(cleared.get("total_requirements")) != TYPE_ARRAY
	proof["unit_type_before_parse_deterministic"] = state.source_unit_type_before_parse_state([], [], []).get("first_requirements") == null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeBeforeParseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
