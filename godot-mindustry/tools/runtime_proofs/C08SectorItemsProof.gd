extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.items() (N2673):
	# core/src/mindustry/type/Sector.java:235-247
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var core_values: Array = [10, 0, 25]
	var info_values: Array = [3, 7, 0]
	var result: Dictionary = state.source_sector_items_state(true, true, false, false, true, core_values, info_values, 3)
	proof["items_played_core_values"] = result.get("items", {}).get("values") == [10, 0, 25]
	proof["items_played_core_total"] = result.get("items", {}).get("total") == 35
	var no_core: Dictionary = state.source_sector_items_state(true, true, false, false, false, core_values, info_values, 3)
	proof["items_played_no_core_empty"] = no_core.get("items", {}).get("values") == [0, 0, 0] and no_core.get("items", {}).get("total") == 0
	var unplayed: Dictionary = state.source_sector_items_state(false, false, false, false, true, core_values, info_values, 3)
	proof["items_unplayed_info_values"] = unplayed.get("items", {}).get("values") == [3, 7, 0] and unplayed.get("items", {}).get("total") == 10
	proof["items_unplayed_ignores_core"] = unplayed.get("items", {}).get("values") != [10, 0, 25]
	result.get("items", {}).get("values")[0] = 999
	proof["items_fresh_copy"] = core_values == [10, 0, 25]
	proof["items_returns_dictionary"] = typeof(result.get("items")) == TYPE_DICTIONARY
	proof["items_returns_one_key_envelope"] = result.size() == 1 and result.has("items")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorItemsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
