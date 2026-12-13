extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# World.endMapLoad() (N2752): tile descriptor list in tiles order;
	# legacy tiles are removed and skipped (continue), build tiles get
	# updateProximity; addDarkness delegates the N2715 sibling; groups
	# resize bounds computed in GD; generating=false; events in order.
	var tiles: Array = [{"is_legacy": false, "has_build": true}, {"is_legacy": true, "has_build": true}, {"is_legacy": false, "has_build": false}, {"is_legacy": true, "has_build": false}]
	var darkened: Array = [false, false, false, false]
	var data: Array = [0, 0, 0, 0]
	var r0: Dictionary = state.source_world_end_map_load_state(tiles, 2, 2, 8, 100.0, darkened, data)
	var ops0: Array = r0.get("ops", [])
	proof["end_ops_java_order"] = ops0.size() == 7 and ops0[0] == ["world_load_end_event"] and ops0[1] == ["update_proximity", 0] and ops0[2] == ["remove_legacy", 1] and ops0[3] == ["remove_legacy", 3] and ops0[4] == ["add_darkness"] and ops0[6] == ["world_load_event"]
	proof["end_legacy_skips_proximity"] = not ops0.has(["update_proximity", 1]) and not ops0.has(["update_proximity", 3])
	proof["end_no_build_no_proximity"] = not ops0.has(["update_proximity", 2])
	var resize_op: Array = ops0[5]
	proof["end_groups_resize_bounds"] = resize_op[0] == "groups_resize" and resize_op[1] == -100.0 and resize_op[2] == -100.0 and resize_op[3] == 216.0 and resize_op[4] == 216.0 and typeof(resize_op[3]) == TYPE_FLOAT
	proof["end_generating_false"] = r0.get("generating") == false and typeof(r0.get("generating")) == TYPE_BOOL
	var r1: Dictionary = state.source_world_end_map_load_state([], 3, 1, 16, 50.0, [true, false, false], [0, 0, 0])
	var ops1: Array = r1.get("ops", [])
	proof["end_empty_tiles_still_full_sequence"] = ops1.size() == 4 and ops1[0] == ["world_load_end_event"] and ops1[1] == ["add_darkness"] and ops1[2][3] == 148.0 and ops1[2][4] == 116.0 and ops1[3] == ["world_load_event"]
	proof["end_darkness_delegates_sibling"] = r1.get("darkness_data") == state.source_world_add_darkness_state(3, 1, [true, false, false], [0, 0, 0]).get("data")
	proof["end_inputs_not_mutated"] = tiles.size() == 4 and data == [0, 0, 0, 0] and darkened == [false, false, false, false]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldEndMapLoadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
