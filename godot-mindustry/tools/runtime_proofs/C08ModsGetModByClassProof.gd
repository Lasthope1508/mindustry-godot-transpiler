extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.getMod(Class) (N2684): core/src/mindustry/mod/Mods.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var mods: Array = [{"name": "alpha", "main_class": "AlphaMod"}, {"name": "beta", "main_class": null}, {"name": "gamma", "main_class": "GammaMod"}, {"name": "delta", "main_class": "GammaMod"}]
	var result: Dictionary = state.source_mods_get_mod_by_class_state(mods, "AlphaMod")
	proof["get_mod_by_class_first_match"] = result.get("mod") == "alpha"
	proof["get_mod_by_class_main_null_skipped"] = state.source_mods_get_mod_by_class_state([{"name": "beta", "main_class": null}], null).get("mod") == null
	var no_match: Dictionary = state.source_mods_get_mod_by_class_state(mods, "MissingMod")
	proof["get_mod_by_class_no_match_null"] = no_match.has("mod") and no_match.get("mod") == null
	proof["get_mod_by_class_null_type_no_match"] = state.source_mods_get_mod_by_class_state(mods, null).get("mod") == null
	proof["get_mod_by_class_empty_mods_null"] = state.source_mods_get_mod_by_class_state([], "AlphaMod").get("mod") == null
	proof["get_mod_by_class_second_match"] = state.source_mods_get_mod_by_class_state(mods, "GammaMod").get("mod") == "gamma"
	proof["get_mod_by_class_duplicate_first_wins"] = state.source_mods_get_mod_by_class_state(mods, "GammaMod").get("mod") != "delta"
	proof["get_mod_by_class_one_key_envelope"] = result.size() == 1 and result.has("mod")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetModByClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
