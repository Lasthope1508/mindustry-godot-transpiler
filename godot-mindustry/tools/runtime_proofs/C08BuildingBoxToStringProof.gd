extends Node

const type_io_state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# TypeIO.BuildingBox.toString() (N2644):
# TypeIO.BuildingBox.toString() (TypeIO.java:1328-1331):
#     public String toString(){
#         return "BuildingBox{" +
#         "pos=" + pos +
#         '}';
#     }
# Frame: pure concatenation of the precomputed pos int.
# This is the BuildingBox override -- UnitBox.toString()
# (same slice) prints id, not pos.

	proof['to_string_value'] = type_io_state.source_building_box_to_string_state(12345).get("to_string") == "BuildingBox{pos=12345}"
	proof['to_string_is_string'] = typeof(type_io_state.source_building_box_to_string_state(12345).get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = type_io_state.source_building_box_to_string_state(12345) == type_io_state.source_building_box_to_string_state(12345)
	proof['to_string_returns_string'] = typeof(type_io_state.source_building_box_to_string_state(12345).get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = type_io_state.source_building_box_to_string_state(12345).has("to_string")
	proof['to_string_result_size_one'] = type_io_state.source_building_box_to_string_state(12345).size() == 1
	proof['to_string_zero'] = type_io_state.source_building_box_to_string_state(0).get("to_string") == "BuildingBox{pos=0}"
	proof['to_string_negative'] = type_io_state.source_building_box_to_string_state(-7).get("to_string") == "BuildingBox{pos=-7}"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BuildingBoxToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
