extends Node

const command_state := preload("res://src/game/SourceUnitCommandState.gd")
const stance_state := preload("res://src/game/SourceUnitStanceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var command: Dictionary = command_state.source_unit_command_get_content_type_state()
	var stance: Dictionary = stance_state.source_unit_stance_get_content_type_state()
	proof["command_exact_value"] = command["content_type"] == "ContentType.unitCommand"
	proof["stance_exact_value"] = stance["content_type"] == "ContentType.unitStance"
	proof["command_exact_keyset"] = command.keys() == ["content_type"]
	proof["stance_exact_keyset"] = stance.keys() == ["content_type"]
	proof["both_values_are_strings"] = typeof(command["content_type"]) == TYPE_STRING and typeof(stance["content_type"]) == TYPE_STRING
	proof["sibling_values_are_distinct"] = command["content_type"] != stance["content_type"] and command["content_type"] != "ContentType.team" and stance["content_type"] != "ContentType.block"
	var repeated: bool = true
	for _iteration in range(3):
		repeated = repeated and command_state.source_unit_command_get_content_type_state() == {"content_type": "ContentType.unitCommand"} and stance_state.source_unit_stance_get_content_type_state() == {"content_type": "ContentType.unitStance"}
	proof["repeated_stateless_calls"] = repeated
	# Mutating caller-owned transport is not mutation of Java enum constants.
	command["content_type"] = "changed transport"
	stance.clear()
	proof["transport_mutation_does_not_change_constant"] = command_state.source_unit_command_get_content_type_state() == {"content_type": "ContentType.unitCommand"} and stance_state.source_unit_stance_get_content_type_state() == {"content_type": "ContentType.unitStance"}
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AiContentTypesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
