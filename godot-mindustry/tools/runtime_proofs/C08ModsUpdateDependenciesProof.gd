extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var found: Dictionary = state.source_mods_update_dependencies_state(["a", "b"], ["c"], ["a", "b"], ["c"])
	proof["all_found"] = found.get("dependencies") == ["a", "b"] and found.get("missing_dependencies") == [] and found.get("missing_soft_dependencies") == []
	var mh: Dictionary = state.source_mods_update_dependencies_state(["a", "gone", "b"], [], ["a", null, "b"], [])
	proof["missing_hard"] = mh.get("missing_dependencies") == ["gone"] and mh.get("dependencies")[1] == null
	var ms: Dictionary = state.source_mods_update_dependencies_state([], ["x", "y"], [], [null, "y"])
	proof["missing_soft"] = ms.get("missing_soft_dependencies") == ["x"] and ms.get("missing_dependencies") == []
	var ord: Dictionary = state.source_mods_update_dependencies_state(["m1", "m2", "m3"], ["s1", "s2"], [null, "m2", null], [null, null])
	proof["order_preserved"] = ord.get("missing_dependencies") == ["m1", "m3"] and ord.get("missing_soft_dependencies") == ["s1", "s2"]
	var empty: Dictionary = state.source_mods_update_dependencies_state([], [], [], [])
	proof["empty_meta"] = empty.get("dependencies") == [] and empty.get("soft_dependencies") == [] and empty.get("missing_dependencies") == []
	var allm: Dictionary = state.source_mods_update_dependencies_state(["a", "b"], ["c"], [null, null], [null])
	proof["all_missing"] = allm.get("missing_dependencies") == ["a", "b"] and allm.get("missing_soft_dependencies") == ["c"]
	var dup: Dictionary = state.source_mods_update_dependencies_state(["a", "a"], [], [null, null], [])
	proof["duplicates_kept"] = dup.get("missing_dependencies") == ["a", "a"]
	var meta: Array = ["a"]
	state.source_mods_update_dependencies_state(meta, [], [null], [])
	proof["inputs_not_mutated"] = meta == ["a"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsUpdateDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
