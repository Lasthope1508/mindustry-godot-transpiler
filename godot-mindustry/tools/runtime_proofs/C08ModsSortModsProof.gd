extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var mods: Array = [{"name": "zeta", "state_ordinal": 1}, {"name": "alpha", "state_ordinal": 0}, {"name": "beta", "state_ordinal": 1}, {"name": "gamma", "state_ordinal": 0}]
	var sorted_mods: Array = state.source_mods_sort_mods_state(mods).get("mods")
	proof["ordinal_first"] = sorted_mods[0].get("name") == "alpha" and sorted_mods[1].get("name") == "gamma" and sorted_mods[2].get("name") == "beta"
	proof["name_tiebreak"] = sorted_mods[2].get("name") == "beta" and sorted_mods[3].get("name") == "zeta"
	var dup: Array = [{"name": "same", "state_ordinal": 2, "tag": 1}, {"name": "same", "state_ordinal": 2, "tag": 2}, {"name": "aaa", "state_ordinal": 2, "tag": 3}]
	var dup_sorted: Array = state.source_mods_sort_mods_state(dup).get("mods")
	proof["stable_equal_keys"] = dup_sorted[0].get("tag") == 3 and dup_sorted[1].get("tag") == 1 and dup_sorted[2].get("tag") == 2
	var cased: Array = state.source_mods_sort_mods_state([{"name": "apple", "state_ordinal": 0}, {"name": "Banana", "state_ordinal": 0}]).get("mods")
	proof["case_sensitive_name"] = cased[0].get("name") == "Banana" and cased[1].get("name") == "apple"
	proof["empty_list"] = state.source_mods_sort_mods_state([]).get("mods") == []
	proof["single_mod"] = state.source_mods_sort_mods_state([{"name": "only", "state_ordinal": 5}]).get("mods").size() == 1
	proof["input_not_mutated"] = mods[0].get("name") == "zeta" and mods[1].get("name") == "alpha"
	var neg: Array = state.source_mods_sort_mods_state([{"name": "b", "state_ordinal": 0}, {"name": "a", "state_ordinal": -1}]).get("mods")
	proof["negative_ordinal"] = neg[0].get("name") == "a" and neg[1].get("name") == "b"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsSortModsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
