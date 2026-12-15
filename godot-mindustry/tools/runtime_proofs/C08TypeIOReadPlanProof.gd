extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var pos: int = -196603
	var nul: Dictionary = state.source_type_io_read_plan_state(0, pos, true, 7, "block_a", 3, 1, "cfg")
	proof["tile_null_no_more_reads"] = nul.get("is_null") == true and nul.get("ops").size() == 2
	var br: Dictionary = state.source_type_io_read_plan_state(1, pos, false, 7, "block_a", 3, 1, "cfg")
	proof["breaking_plan"] = br.get("plan").get("breaking") == true and br.get("ops").size() == 2
	var place: Dictionary = state.source_type_io_read_plan_state(0, pos, false, 7, "block_a", 3, 1, "cfg")
	proof["place_with_config"] = place.get("plan").get("config") == "cfg" and place.get("plan").get("block") == "block_a" and place.get("plan").get("rotation") == 3
	var disc: Dictionary = state.source_type_io_read_plan_state(0, pos, false, 7, "block_a", 3, 0, "cfg")
	proof["config_read_but_discarded"] = disc.get("plan").get("config") == null and disc.get("ops").has(["read_object_safe", "cfg"])
	var two: Dictionary = state.source_type_io_read_plan_state(0, pos, false, 7, "block_a", 3, 2, "cfg")
	proof["has_config_byte_two_false"] = two.get("plan").get("config") == null
	proof["unpack_negative"] = place.get("plan").get("x") == -3 and place.get("plan").get("y") == 5
	proof["type_zero_place"] = place.get("plan").get("breaking") == false
	proof["ops_order_exact"] = place.get("ops") == [["read_b", 0], ["read_i", pos], ["read_s", 7], ["read_b", 3], ["read_b", 1], ["read_object_safe", "cfg"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadPlanProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
