extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var mixed: Dictionary = state.source_universe_update_global_state([{"name": "sun", "has_parent": false}, {"name": "serpulo", "has_parent": true}, {"name": "erekir", "has_parent": false}])
	proof["universe_update_global_roots_only"] = mixed.get("updated") == ["sun", "erekir"]
	proof["universe_update_global_ops"] = mixed.get("ops") == [["update_planet", "sun"], ["update_planet", "erekir"]]
	var none: Dictionary = state.source_universe_update_global_state([{"name": "serpulo", "has_parent": true}])
	proof["universe_update_global_no_roots"] = none.get("updated", [1]).is_empty() and none.get("ops", [1]).is_empty()
	var empty: Dictionary = state.source_universe_update_global_state([])
	proof["universe_update_global_empty"] = empty.get("updated", [1]).is_empty()
	var dup: Dictionary = state.source_universe_update_global_state([{"name": "sun", "has_parent": false}, {"name": "sun", "has_parent": false}])
	proof["universe_update_global_duplicates_kept"] = dup.get("updated") == ["sun", "sun"]
	var order: Dictionary = state.source_universe_update_global_state([{"name": "b", "has_parent": false}, {"name": "a", "has_parent": false}])
	proof["universe_update_global_visited_order"] = order.get("updated") == ["b", "a"]
	proof["universe_update_global_child_skipped"] = not mixed.get("updated", []).has("serpulo")
	var single: Dictionary = state.source_universe_update_global_state([{"name": "sun", "has_parent": false}])
	proof["universe_update_global_single_root"] = single.get("ops") == [["update_planet", "sun"]]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateGlobalProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
