extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.getModStrings() (N2615):
	# Mods.java:990-991: select the mods that are
	# not hidden and enabled, then map each to its
	# name:version string. Frame: each mods entry
	# is a precomputed Dictionary {hidden, enabled,
	# name, version}.
	var mods: Array = [
		{"hidden": false, "enabled": true, "name": "alpha", "version": "1.0"},
		{"hidden": true, "enabled": true, "name": "beta", "version": "2.0"},
		{"hidden": false, "enabled": false, "name": "gamma", "version": "3.0"},
		{"hidden": false, "enabled": true, "name": "delta", "version": "4.2"},
	]
	var result: Dictionary = state.source_mods_get_mod_strings_state(mods)
	proof["mod_strings_filters_hidden_and_disabled"] = result.get("mod_strings") == ["alpha:1.0", "delta:4.2"]
	var solo: Dictionary = state.source_mods_get_mod_strings_state([{"hidden": false, "enabled": true, "name": "solo", "version": "9.9"}])
	proof["mod_strings_format_name_colon_version"] = solo.get("mod_strings") == ["solo:9.9"]
	var ordered: Dictionary = state.source_mods_get_mod_strings_state([
		{"hidden": false, "enabled": true, "name": "zeta", "version": "1"},
		{"hidden": false, "enabled": true, "name": "mid", "version": "2"},
		{"hidden": false, "enabled": true, "name": "apex", "version": "3"},
	])
	proof["mod_strings_preserves_order"] = ordered.get("mod_strings") == ["zeta:1", "mid:2", "apex:3"]
	var none_qualify: Dictionary = state.source_mods_get_mod_strings_state([
		{"hidden": true, "enabled": true, "name": "beta", "version": "2.0"},
		{"hidden": false, "enabled": false, "name": "gamma", "version": "3.0"},
	])
	proof["mod_strings_empty_when_none_qualify"] = none_qualify.get("mod_strings") == []
	var empty: Dictionary = state.source_mods_get_mod_strings_state([])
	proof["mod_strings_empty_input_gives_empty"] = empty.get("mod_strings") == []
	proof["mod_strings_returns_one_key_envelope"] = result.size() == 1 and result.has("mod_strings")
	var again: Dictionary = state.source_mods_get_mod_strings_state(mods)
	proof["mod_strings_deterministic"] = again == result
	var third: Dictionary = state.source_mods_get_mod_strings_state(mods)
	proof["mod_strings_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetModStringsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
