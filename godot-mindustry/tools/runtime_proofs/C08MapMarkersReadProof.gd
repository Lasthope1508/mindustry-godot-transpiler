extends Node

const state := preload("res://src/game/SourceMapObjectivesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var old: Dictionary = {"token": "old", "array_index": 0}
	var a: Dictionary = {"token": "a", "array_index": 99}
	var b: Dictionary = {"token": "b", "array_index": 99}
	var r: Dictionary = state.source_map_markers_read_state([[5, a], [9, b]], [old], {1: old})
	proof["read_builds_map_and_all"] = r.get("count") == 2 and r.get("all").size() == 2 and r.get("map").size() == 2 and r.get("map")[5].get("token") == "a" and r.get("map")[9].get("token") == "b"
	proof["read_assigns_array_index"] = r.get("all")[0].get("array_index") == 0 and r.get("all")[1].get("array_index") == 1
	proof["read_clears_previous"] = not r.get("map").has(1) and r.get("all")[0].get("token") == "a"
	var empty: Dictionary = state.source_map_markers_read_state([], [old], {1: old})
	proof["read_empty_entries"] = empty.get("count") == 0 and empty.get("all") == [] and empty.get("map") == {}
	var c: Dictionary = {"token": "c", "array_index": 99}
	var dup: Dictionary = state.source_map_markers_read_state([[5, a], [5, c]], [], {})
	proof["read_duplicate_id_last_wins_map"] = dup.get("map").size() == 1 and dup.get("map")[5].get("token") == "c"
	proof["read_duplicate_id_both_in_all"] = dup.get("all").size() == 2 and dup.get("all")[0].get("array_index") == 0 and dup.get("all")[1].get("array_index") == 1
	var rev: Dictionary = state.source_map_markers_read_state([[9, b], [5, a]], [], {})
	proof["read_order_preserved"] = rev.get("all")[0].get("token") == "b" and rev.get("all")[1].get("token") == "a"
	proof["read_inputs_not_mutated"] = a.get("array_index") == 99 and b.get("array_index") == 99 and old.get("array_index") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapMarkersReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
