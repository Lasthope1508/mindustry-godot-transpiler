extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var z: Dictionary = state.source_type_io_read_unit_state(0, 42, "unit_a", "bldg", true, "tile_unit")
	proof["type_zero_null_no_lookup"] = z.get("result") == null and z.get("unit_lookup_checked") == false and z.get("building_checked") == false
	var two: Dictionary = state.source_type_io_read_unit_state(2, 42, "unit_a", null, false, null)
	proof["type_two_unit_lookup"] = two.get("result") == "unit_a" and two.get("unit_lookup_checked") == true and two.get("ops")[2] == ["unit_get_by_id", 42]
	proof["type_two_missing_unit_null"] = state.source_type_io_read_unit_state(2, 42, null, null, false, null).get("result") == null
	var one: Dictionary = state.source_type_io_read_unit_state(1, 99, null, "bldg", true, "tile_unit")
	proof["type_one_control_block_unit"] = one.get("result") == "tile_unit" and one.get("building_checked") == true and one.get("ops")[2] == ["world_build", 99]
	proof["type_one_non_control_null"] = state.source_type_io_read_unit_state(1, 99, null, "bldg", false, "tile_unit").get("result") == null
	proof["type_one_no_building_null"] = state.source_type_io_read_unit_state(1, 99, null, null, true, "tile_unit").get("result") == null
	var unk: Dictionary = state.source_type_io_read_unit_state(3, 42, "unit_a", "bldg", true, "tile_unit")
	proof["unknown_type_null_no_lookup"] = unk.get("result") == null and unk.get("unit_lookup_checked") == false and unk.get("building_checked") == false and state.source_type_io_read_unit_state(-1, 42, "unit_a", null, false, null).get("result") == null
	proof["id_read_before_type_check"] = z.get("ops") == [["read_b", 0], ["read_i", 42]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadUnitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
