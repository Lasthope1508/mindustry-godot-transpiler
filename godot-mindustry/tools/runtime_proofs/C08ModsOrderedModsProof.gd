extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.orderedMods() (N2679):
	# core/src/mindustry/mod/Mods.java:598-608
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var mods: Array = [
		{"name": "Beta", "internal_name": "beta", "enabled": true, "dependencies": ["alpha"], "soft_dependencies": []},
		{"name": "Alpha", "internal_name": "alpha", "enabled": true, "dependencies": [], "soft_dependencies": []},
		{"name": "Gamma", "internal_name": "gamma", "enabled": false, "dependencies": [], "soft_dependencies": []},
	]
	var result: Dictionary = state.source_mods_ordered_mods_state(null, mods, ["beta", "alpha"], {})
	proof["ordered_mods_dependency_order"] = result.get("ordered_mods") == ["Alpha", "Beta"]
	proof["ordered_mods_disabled_excluded"] = not result.get("ordered_mods", []).has("Gamma")
	proof["ordered_mods_cache_hit"] = state.source_mods_ordered_mods_state(["Cached"], mods, [], {}).get("ordered_mods") == ["Cached"]
	proof["ordered_mods_empty_cache_hit"] = state.source_mods_ordered_mods_state([], mods, ["beta", "alpha"], {}).get("ordered_mods") == []
	proof["ordered_mods_cache_state_set"] = result.get("last_ordered_mods") == ["Alpha", "Beta"]
	var delta: Array = [{"name": "Delta", "internal_name": "delta", "enabled": true, "dependencies": ["missing"], "soft_dependencies": []}]
	proof["ordered_mods_missing_dependency_included"] = state.source_mods_ordered_mods_state(null, delta, ["delta"], {}).get("ordered_mods") == ["Delta"]
	proof["ordered_mods_empty"] = state.source_mods_ordered_mods_state(null, [], [], {}).get("ordered_mods") == []
	proof["ordered_mods_two_key_envelope"] = result.size() == 2 and result.has("ordered_mods") and result.has("last_ordered_mods")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsOrderedModsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
