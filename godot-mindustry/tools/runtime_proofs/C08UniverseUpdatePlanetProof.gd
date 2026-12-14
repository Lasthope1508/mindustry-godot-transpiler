extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var root: Dictionary = state.source_universe_update_planet_state("sun", [1.0, 2.0, 3.0], false, [10.0, 10.0, 10.0], ["serpulo", "erekir"])
	proof["universe_update_planet_root_position"] = root.get("position") == [1.0, 2.0, 3.0]
	proof["universe_update_planet_root_ops"] = root.get("ops") == [["set_zero"], ["add_parent_offset", "sun"], ["update_planet", "serpulo"], ["update_planet", "erekir"]]
	var child: Dictionary = state.source_universe_update_planet_state("serpulo", [1.0, -2.0, 0.5], true, [10.0, 20.0, 30.0], [])
	proof["universe_update_planet_child_position"] = child.get("position") == [11.0, 18.0, 30.5]
	proof["universe_update_planet_child_ops"] = child.get("ops") == [["set_zero"], ["add_parent_offset", "serpulo"], ["add_parent_position"]]
	proof["universe_update_planet_children_order"] = root.get("children_updated") == ["serpulo", "erekir"]
	proof["universe_update_planet_no_children"] = child.get("children_updated", [1]).is_empty()
	var zero: Dictionary = state.source_universe_update_planet_state("x", [0.0, 0.0, 0.0], true, [0.0, 0.0, 0.0], ["x"])
	proof["universe_update_planet_zero"] = zero.get("position") == [0.0, 0.0, 0.0] and zero.get("children_updated") == ["x"]
	var dup: Dictionary = state.source_universe_update_planet_state("sun", [0.0, 0.0, 0.0], false, [0.0, 0.0, 0.0], ["a", "a"])
	proof["universe_update_planet_duplicate_children"] = dup.get("children_updated") == ["a", "a"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdatePlanetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
