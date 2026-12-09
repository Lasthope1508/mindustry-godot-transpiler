extends Node

const data_patcher_state := preload("res://src/game/SourceDataPatcherState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# DataPatcher.FieldData.toString() (N2644):
# DataPatcher.FieldData.toString() (DataPatcher.java:841-846):
#     public String toString(){
#         return "FieldData{" +
#         "type=" + type +
#         ", elementType=" + elementType +
#         ", keyType=" + keyType +
#         '}';
#     }
# Frame: the three Class fields arrive precomputed as their
# simple names (or null); Java concat prints a null Class as
# "null" and GD str(null) does the same.

	proof['to_string_value'] = data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map").get("to_string") == "FieldData{type=String, elementType=Integer, keyType=Map}"
	proof['to_string_is_string'] = typeof(data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map").get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map") == data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map")
	proof['to_string_returns_string'] = typeof(data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map").get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map").has("to_string")
	proof['to_string_result_size_one'] = data_patcher_state.source_field_data_to_string_state("String", "Integer", "Map").size() == 1
	proof['to_string_null_type'] = data_patcher_state.source_field_data_to_string_state(null, "Integer", null).get("to_string") == "FieldData{type=null, elementType=Integer, keyType=null}"
	proof['to_string_all_null'] = data_patcher_state.source_field_data_to_string_state(null, null, null).get("to_string") == "FieldData{type=null, elementType=null, keyType=null}"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FieldDataToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
