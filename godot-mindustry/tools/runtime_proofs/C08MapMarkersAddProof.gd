extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _marker(token: String, array_index: int) -> Dictionary:
	return {"token": token, "array_index": array_index}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapMarkers.add(int, ObjectiveMarker) (N2693):
	# core/src/mindustry/game/MapMarkers.java. Frame: map Dictionary
	# id -> marker Dictionary {token, array_index}, all Array of the
	# same marker Dictionaries; mutation is in place, as in Java.

	var map: Dictionary = {}
	var all: Array = []
	var a := _marker("a", -1)
	var added: Dictionary = state.source_map_markers_add_state(7, a, map, all)
	proof["add_append_index"] = all.size() == 1 and a.get("array_index") == 0 and is_same(map[7], a) and is_same(all[0], a) and added.get("error") == ""
	var b := _marker("b", -1)
	state.source_map_markers_add_state(8, b, map, all)
	proof["add_second_index"] = all.size() == 2 and b.get("array_index") == 1 and is_same(all[1], b)
	var c := _marker("c", -1)
	state.source_map_markers_add_state(7, c, map, all)
	proof["add_replace_keeps_index"] = all.size() == 2 and c.get("array_index") == 0 and is_same(all[0], c) and is_same(map[7], c)
	proof["add_replace_prev_unchanged"] = a.get("array_index") == 0
	var null_result: Dictionary = state.source_map_markers_add_state(9, null, map, all)
	proof["add_null_noop"] = all.size() == 2 and not map.has(9) and null_result.get("marker") == null
	state.source_map_markers_add_state(10, c, map, all)
	proof["add_same_marker_other_id"] = all.size() == 3 and is_same(all[0], c) and is_same(all[2], c) and c.get("array_index") == 2 and is_same(map[10], c)
	proof["add_identity"] = is_same(added.get("map"), map) and is_same(added.get("all"), all) and is_same(added.get("marker"), a)
	var stale := _marker("stale", 5)
	var map2: Dictionary = {3: stale}
	var all2: Array = [stale]
	var fresh := _marker("fresh", -1)
	var oob: Dictionary = state.source_map_markers_add_state(3, fresh, map2, all2)
	proof["add_replace_oob_error"] = oob.get("error") != "" and is_same(map2[3], fresh) and all2.size() == 1 and is_same(all2[0], stale) and fresh.get("array_index") == -1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersAddProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
