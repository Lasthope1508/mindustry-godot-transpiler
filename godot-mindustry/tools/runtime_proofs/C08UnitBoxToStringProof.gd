extends Node

const type_io_state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# TypeIO.UnitBox.toString() (N2644):
# TypeIO.UnitBox.toString() (TypeIO.java:1349-1352):
#     public String toString(){
#         return "UnitBox{" +
#         "id=" + id +
#         '}';
#     }
# Frame: pure concatenation of the precomputed id int.
# This is the UnitBox override -- BuildingBox.toString()
# (same slice) prints pos, not id.

	proof['to_string_value'] = type_io_state.source_unit_box_to_string_state(99).get("to_string") == "UnitBox{id=99}"
	proof['to_string_is_string'] = typeof(type_io_state.source_unit_box_to_string_state(99).get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = type_io_state.source_unit_box_to_string_state(99) == type_io_state.source_unit_box_to_string_state(99)
	proof['to_string_returns_string'] = typeof(type_io_state.source_unit_box_to_string_state(99).get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = type_io_state.source_unit_box_to_string_state(99).has("to_string")
	proof['to_string_result_size_one'] = type_io_state.source_unit_box_to_string_state(99).size() == 1
	proof['to_string_zero'] = type_io_state.source_unit_box_to_string_state(0).get("to_string") == "UnitBox{id=0}"
	proof['to_string_large'] = type_io_state.source_unit_box_to_string_state(2147483647).get("to_string") == "UnitBox{id=2147483647}"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnitBoxToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
