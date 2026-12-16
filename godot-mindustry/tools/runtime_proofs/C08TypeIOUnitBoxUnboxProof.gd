extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_type_io_unit_box_unbox_state(42, "unit_a")
	proof["returns_unit"] = r.get("result") == "unit_a"
	proof["returns_null_when_missing"] = state.source_type_io_unit_box_unbox_state(42, null).get("result") == null
	var neg: Dictionary = state.source_type_io_unit_box_unbox_state(-1, null)
	proof["minus_one_id_looked_up"] = neg.get("ops") == [["groups_unit_get_by_id", -1]] and neg.get("result") == null
	proof["ops_get_by_id_only"] = r.get("ops") == [["groups_unit_get_by_id", 42]]
	proof["id_value_in_ops"] = state.source_type_io_unit_box_unbox_state(7, "u").get("ops")[0] == ["groups_unit_get_by_id", 7]
	proof["token_unchanged"] = state.source_type_io_unit_box_unbox_state(1, "unit_token").get("result") == "unit_token"
	proof["zero_id_looked_up"] = state.source_type_io_unit_box_unbox_state(0, "u0").get("ops")[0] == ["groups_unit_get_by_id", 0]
	proof["max_id_preserved"] = state.source_type_io_unit_box_unbox_state(2147483647, "u").get("ops")[0] == ["groups_unit_get_by_id", 2147483647]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOUnitBoxUnboxProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
