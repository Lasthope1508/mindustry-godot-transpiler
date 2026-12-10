extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.LoadRun.compareTo(LoadRun) (N2671):
	# core/src/mindustry/mod/Mods.java
	# Frame inputs are precomputed (see the register script).

	var equal: Dictionary = state.source_mods_load_run_compare_to_state("alpha", "a.json", "alpha", "a.json")
	var mod_neg: Dictionary = state.source_mods_load_run_compare_to_state("alpha", "z.json", "beta", "a.json")
	var mod_pos: Dictionary = state.source_mods_load_run_compare_to_state("beta", "a.json", "alpha", "z.json")
	var tie: Dictionary = state.source_mods_load_run_compare_to_state("alpha", "a.json", "alpha", "b.json")
	var prefix: Dictionary = state.source_mods_load_run_compare_to_state("mod", "a.json", "modx", "a.json")
	var exact: Dictionary = state.source_mods_load_run_compare_to_state("a", "a.json", "c", "a.json")
	var again: Dictionary = state.source_mods_load_run_compare_to_state("alpha", "a.json", "alpha", "b.json")
	var _interleaved: Dictionary = state.source_mods_list_state([])
	var third: Dictionary = state.source_mods_load_run_compare_to_state("alpha", "a.json", "alpha", "b.json")
	proof["equal_runs_compare_zero"] = equal.get("compare_to") == 0
	proof["mod_name_decides_negative"] = mod_neg.get("compare_to") == -1
	proof["mod_name_decides_positive"] = mod_pos.get("compare_to") == 1
	proof["file_name_breaks_tie"] = tie.get("compare_to") == -1
	proof["prefix_shorter_is_negative"] = prefix.get("compare_to") == -1
	proof["char_difference_is_exact"] = exact.get("compare_to") == -2
	proof["compare_to_deterministic"] = again == tie
	proof["compare_to_stateless_across_calls"] = third == tie

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLoadRunCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
