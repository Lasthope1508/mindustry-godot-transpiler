extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var breaking: Dictionary = state.source_type_io_write_plan_state({"breaking": true, "x": 3, "y": -2})
	proof["breaking_two_ops"] = breaking.get("ops") == [["b", 1], ["i", 262142]]
	var place: Dictionary = state.source_type_io_write_plan_state({"breaking": false, "x": 1, "y": 2, "block_id": 7, "rotation": 3, "config_ops": [["b", 5]]})
	proof["place_full_ops"] = place.get("ops") == [["b", 0], ["i", 65538], ["s", 7], ["b", 3], ["b", 1], ["b", 5]]
	var narrow: Dictionary = state.source_type_io_write_plan_state({"breaking": true, "x": 40000, "y": 70000})
	proof["pack_narrowing"] = narrow.get("ops")[1] == ["i", -1673522832]
	var wide: Dictionary = state.source_type_io_write_plan_state({"breaking": false, "x": 0, "y": 0, "block_id": 40000, "rotation": 200, "config_ops": []})
	proof["block_id_narrowing"] = wide.get("ops")[2] == ["s", -25536]
	proof["rotation_narrowing"] = wide.get("ops")[3] == ["b", -56]
	proof["always_config_byte"] = place.get("ops")[4] == ["b", 1] and wide.get("ops")[4] == ["b", 1]
	var nb: Dictionary = state.source_type_io_write_plan_state({"breaking": false, "x": 1, "y": 2, "block_is_null": true})
	proof["null_block_throws_partial"] = nb.get("throws") == true and nb.get("ops").size() == 2
	var np: Dictionary = state.source_type_io_write_plan_state({"is_null": true})
	proof["null_plan_throws_empty"] = np.get("throws") == true and np.get("ops") == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOWritePlanProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
