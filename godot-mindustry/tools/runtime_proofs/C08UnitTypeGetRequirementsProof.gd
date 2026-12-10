extends Node

const state := preload("res://src/game/SourceUnitTypeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UnitType.getRequirements(UnitType[], float[]) (N2662):
	# UnitType.java:1350-1398. Frame: the precomputed block
	# lookup (which kind matched + its data) arrives
	# precomputed; the content.blocks() search is NOT ported.
	var reconstructor: Dictionary = state.source_unit_type_get_requirements_state("reconstructor", "dagger", 60.0, [{"item": "copper", "amount": 20}, {"item": "lead", "amount": 10}], 0.0, [])
	proof["get_requirements_reconstructor_branch"] = reconstructor.get("requirements") == [{"item": "copper", "amount": 20}, {"item": "lead", "amount": 10}] and reconstructor.get("prev_unit") == "dagger" and reconstructor.get("time") == 60.0 and reconstructor.get("branch") == "reconstructor"
	var factory: Dictionary = state.source_unit_type_get_requirements_state("factory", null, 0.0, null, 45.0, [{"item": "silicon", "amount": 30}])
	proof["get_requirements_factory_branch"] = factory.get("requirements") == [{"item": "silicon", "amount": 30}] and factory.get("prev_unit") == null and factory.get("time") == 45.0 and factory.get("branch") == "factory"
	var blocks: Dictionary = state.source_unit_type_get_requirements_state("assembler", null, 0.0, null, 30.0, [{"item": "tungsten-wall-large", "amount": 2, "kind": "block", "requirements": [{"item": "copper", "amount": 10}, {"item": "lead", "amount": 5}, {"item": "silicon", "amount": 0}]}, {"item": "copper", "amount": 3, "kind": "block", "requirements": [{"item": "copper", "amount": 4}]}])
	proof["get_requirements_assembler_expands_blocks"] = blocks.get("requirements") == [{"item": "copper", "amount": 32}, {"item": "lead", "amount": 10}] and blocks.get("time") == 30.0 and blocks.get("branch") == "assembler"
	var units: Dictionary = state.source_unit_type_get_requirements_state("assembler", null, 0.0, null, 50.0, [{"item": "stell", "amount": 3, "kind": "unit", "requirements": [{"item": "beryllium", "amount": 4}, {"item": "copper", "amount": 2}]}, {"item": "quell", "amount": 1, "kind": "unit", "requirements": [{"item": "copper", "amount": 5}]}])
	proof["get_requirements_assembler_expands_units"] = units.get("requirements") == [{"item": "beryllium", "amount": 12}, {"item": "copper", "amount": 11}] and units.get("time") == 50.0 and units.get("branch") == "assembler"
	var none: Dictionary = state.source_unit_type_get_requirements_state("none", null, 0.0, null, 0.0, [])
	proof["get_requirements_none_returns_null"] = none.get("requirements") == null and none.get("prev_unit") == null and none.get("time") == 0.0 and none.get("branch") == "none"
	proof["get_requirements_envelope_keys_exact"] = factory.keys() == ["requirements", "prev_unit", "time", "branch"]
	var again: Dictionary = state.source_unit_type_get_requirements_state("factory", null, 0.0, null, 45.0, [{"item": "silicon", "amount": 30}])
	proof["get_requirements_deterministic"] = again == factory
	var third: Dictionary = state.source_unit_type_get_requirements_state("factory", null, 0.0, null, 45.0, [{"item": "silicon", "amount": 30}])
	proof["get_requirements_stateless_across_calls"] = third == factory
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitTypeGetRequirementsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
