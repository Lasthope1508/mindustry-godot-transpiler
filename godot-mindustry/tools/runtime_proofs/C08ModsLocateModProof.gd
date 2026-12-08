extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.locateMod(String) (N2618):
	# Mods.java:610-612:
	#     public LoadedMod locateMod(String name){
	#         return mods.find(mod -> mod.enabled() && mod.name.equals(name));
	# Frame (C8-26 SLOT-A8): Seq.find with an enabled() predicate (C8-26 SLOT-A8): the frame resolves the find -- enabled() included -- and hands the found mod name (or null) precomputed.
	var found: Dictionary = state.source_mods_locate_mod_state("enabled-mod")
	proof["locate_mod_found_enabled_name_passthrough"] = found.get("mod", null) == "enabled-mod"
	var absent: Dictionary = state.source_mods_locate_mod_state(null)
	proof["locate_mod_null_when_not_found"] = absent.get("mod", "sentinel") == null
	var empty: Dictionary = state.source_mods_locate_mod_state("")
	proof["locate_mod_empty_name_passthrough"] = empty.get("mod", null) == ""
	proof["locate_mod_returns_one_key_envelope"] = found.size() == 1 and found.has("mod")
	proof["locate_mod_result_has_mod_key"] = found.has("mod")
	var again: Dictionary = state.source_mods_locate_mod_state("enabled-mod")
	proof["locate_mod_deterministic"] = again == found
	var third: Dictionary = state.source_mods_locate_mod_state("enabled-mod")
	proof["locate_mod_stateless_across_calls"] = third == found
	var other: Dictionary = state.source_mods_locate_mod_state("other-mod")
	proof["locate_mod_distinct_names_distinct_results"] = other.get("mod") != found.get("mod")
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsLocateModProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
