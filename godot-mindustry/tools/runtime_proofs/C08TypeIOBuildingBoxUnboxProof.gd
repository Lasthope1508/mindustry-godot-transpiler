extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_building_box_unbox_state(65537, "bldg_a")
	proof["returns_building"] = r.get("result") == "bldg_a"
	proof["returns_null_when_missing"] = state.source_type_io_building_box_unbox_state(65537, null).get("result") == null
	var neg: Dictionary = state.source_type_io_building_box_unbox_state(-1, null)
	proof["minus_one_pos_looked_up"] = neg.get("ops") == [["world_build", -1]] and neg.get("result") == null
	proof["ops_world_build_only"] = r.get("ops") == [["world_build", 65537]]
	proof["pos_value_in_ops"] = state.source_type_io_building_box_unbox_state(131073, "b").get("ops")[0] == ["world_build", 131073]
	proof["token_unchanged"] = state.source_type_io_building_box_unbox_state(1, "bldg_token").get("result") == "bldg_token"
	proof["zero_pos_looked_up"] = state.source_type_io_building_box_unbox_state(0, "b0").get("ops")[0] == ["world_build", 0]
	proof["packed_pos_preserved"] = state.source_type_io_building_box_unbox_state(-2147483648, "b").get("ops")[0] == ["world_build", -2147483648]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOBuildingBoxUnboxProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
