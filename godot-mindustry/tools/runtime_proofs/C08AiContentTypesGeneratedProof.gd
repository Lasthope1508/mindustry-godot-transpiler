extends Node

const generated_command := preload("res://src/generated/classes/mindustry/ai/UnitCommand.gd")
const generated_stance := preload("res://src/generated/classes/mindustry/ai/UnitStance.gd")
const command_state := preload("res://src/game/SourceUnitCommandState.gd")
const stance_state := preload("res://src/game/SourceUnitStanceState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var command := generated_command.new()
	var stance := generated_stance.new()
	var command_value: Variant = command.java_method_getContentType_3()
	var stance_value: Variant = stance.java_method_getContentType_5()
	var proof: Dictionary = {}
	proof["command_exact_value"] = command_value == "ContentType.unitCommand"
	proof["stance_exact_value"] = stance_value == "ContentType.unitStance"
	proof["command_is_string"] = typeof(command_value) == TYPE_STRING
	proof["stance_is_string"] = typeof(stance_value) == TYPE_STRING
	proof["canonical_helper_agreement"] = command_value == command_state.source_unit_command_get_content_type_state()["content_type"] and stance_value == stance_state.source_unit_stance_get_content_type_state()["content_type"]
	var repeated: bool = true
	for _iteration in range(3):
		repeated = repeated and command.java_method_getContentType_3() == "ContentType.unitCommand" and stance.java_method_getContentType_5() == "ContentType.unitStance"
	proof["repeat_calls"] = repeated
	proof["sibling_values_distinct"] = command_value != stance_value
	proof["fresh_instances_agree"] = generated_command.new().java_method_getContentType_3() == "ContentType.unitCommand" and generated_stance.new().java_method_getContentType_5() == "ContentType.unitStance"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AiContentTypesGeneratedProof", proof)
	if DisplayServer.get_name() == "headless":
		get_tree().quit(proof_state.exit_code(proof))
