extends Node

const state := preload("res://src/game/SourceWorldState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- World.addMapLoader(Map, Runnable) (N2690): core/src/mindustry/core/World.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var loaders: Dictionary = {"map_a": "loader_a"}
	var added: Dictionary = state.source_world_add_map_loader_state(loaders, "map_b", "loader_b").get("custom_map_loaders")
	proof["add_map_loader_new_key"] = added.get("map_b") == "loader_b" and added.get("map_a") == "loader_a"
	var overwritten: Dictionary = state.source_world_add_map_loader_state(loaders, "map_a", "loader_new").get("custom_map_loaders")
	proof["add_map_loader_overwrite"] = overwritten.get("map_a") == "loader_new" and overwritten.size() == 1
	proof["add_map_loader_input_unmutated"] = loaders.size() == 1 and loaders.get("map_a") == "loader_a"
	var null_loader: Dictionary = state.source_world_add_map_loader_state(loaders, "map_c", null).get("custom_map_loaders")
	proof["add_map_loader_null_loader"] = null_loader.has("map_c") and null_loader.get("map_c") == null
	proof["add_map_loader_keeps_others"] = added.size() == 2
	proof["add_map_loader_result_is_new"] = not is_same(added, loaders)
	proof["add_map_loader_size"] = state.source_world_add_map_loader_state({}, "only", "loader").get("custom_map_loaders").size() == 1
	proof["add_map_loader_one_key"] = state.source_world_add_map_loader_state(loaders, "map_b", "loader_b").size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08WorldAddMapLoaderProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
