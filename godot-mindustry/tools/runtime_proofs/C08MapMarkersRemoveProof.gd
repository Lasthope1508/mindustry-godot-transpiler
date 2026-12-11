extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _marker(token: String, array_index: int) -> Dictionary:
	return {"token": token, "array_index": array_index}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- MapMarkers.remove(int) (N2693):
	# core/src/mindustry/game/MapMarkers.java. Frame: map Dictionary
	# id -> marker Dictionary {token, array_index}, all Array of the
	# same marker Dictionaries; arc Seq is unordered, so removal
	# swaps the last element into the hole and only that swapped
	# element gets its array_index fixed (bug-faithful).

	var a := _marker("a", 0)
	var b := _marker("b", 1)
	var c := _marker("c", 2)
	var map: Dictionary = {7: a, 8: b, 9: c}
	var all: Array = [a, b, c]
	var removed: Dictionary = state.source_map_markers_remove_state(7, map, all)
	proof["remove_middle_swaps_last"] = all.size() == 2 and is_same(all[0], c) and is_same(all[1], b) and c.get("array_index") == 0 and removed.get("error") == ""
	proof["remove_only_swapped_fixed"] = b.get("array_index") == 1 and a.get("array_index") == 0
	state.source_map_markers_remove_state(8, map, all)
	proof["remove_last_no_fix"] = all.size() == 1 and is_same(all[0], c) and c.get("array_index") == 0 and b.get("array_index") == 1
	var absent: Dictionary = state.source_map_markers_remove_state(42, map, all)
	proof["remove_absent_noop"] = all.size() == 1 and map.size() == 1 and absent.get("error") == ""
	state.source_map_markers_remove_state(9, map, all)
	proof["remove_only_element"] = all.is_empty() and map.is_empty() and c.get("array_index") == 0
	proof["remove_identity"] = is_same(removed.get("map"), map) and is_same(removed.get("all"), all)
	var stale := _marker("stale", 5)
	var map2: Dictionary = {3: stale}
	var all2: Array = [stale]
	var oob: Dictionary = state.source_map_markers_remove_state(3, map2, all2)
	proof["remove_oob_error"] = oob.get("error") != "" and not map2.has(3) and all2.size() == 1 and is_same(all2[0], stale)
	var d := _marker("d", 0)
	var e := _marker("e", 1)
	var map3: Dictionary = {1: d, 2: e}
	var all3: Array = [d, e]
	state.source_map_markers_remove_state(1, map3, all3)
	var f := _marker("f", -1)
	state.source_map_markers_add_state(3, f, map3, all3)
	proof["remove_then_add_reuses"] = all3.size() == 2 and is_same(all3[0], e) and e.get("array_index") == 0 and is_same(all3[1], f) and f.get("array_index") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersRemoveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
