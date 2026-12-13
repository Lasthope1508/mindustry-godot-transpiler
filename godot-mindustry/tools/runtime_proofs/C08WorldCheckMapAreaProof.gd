extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.checkMapArea(int, int, int, int) (N2749, core/src/mindustry/core/World.java)
	var outside: Dictionary = {"enabled": false, "auto_reset_enabled": true, "tile_x": 50, "tile_y": 50}
	var inside: Dictionary = {"enabled": false, "auto_reset_enabled": true, "tile_x": 5, "tile_y": 5}
	var edge: Dictionary = {"enabled": false, "auto_reset_enabled": true, "tile_x": 10, "tile_y": 10}
	var enabled_out: Dictionary = {"enabled": true, "auto_reset_enabled": true, "tile_x": 50, "tile_y": 50}
	var no_reset: Dictionary = {"enabled": false, "auto_reset_enabled": false, "tile_x": 50, "tile_y": 50}
	var teams: Array = [[outside, inside], [edge, enabled_out, no_reset]]
	var r: Dictionary = state.source_world_check_map_area_state(0, 0, 10, 10, teams)
	var out: Array = r.get("teams")
	proof["check_reset_outside"] = out[0][0].get("enabled") == true
	proof["check_inside_kept_disabled"] = out[0][1].get("enabled") == false
	proof["check_edge_inclusive"] = out[1][0].get("enabled") == false
	proof["check_enabled_untouched"] = out[1][1].get("enabled") == true
	proof["check_auto_reset_false"] = out[1][2].get("enabled") == false
	proof["check_ops_order_all_buildings"] = r.get("ops") == [["check_allow_update", 0, 0], ["check_allow_update", 0, 1], ["check_allow_update", 1, 0], ["check_allow_update", 1, 1], ["check_allow_update", 1, 2]]
	proof["check_input_not_mutated"] = outside.get("enabled") == false and not is_same(out[0][0], outside)
	proof["check_result_keys"] = r.keys() == ["teams", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldCheckMapAreaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
