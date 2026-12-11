extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.hasBase() (N2672):
	# core/src/mindustry/type/Sector.java:135-137
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_has_base_state(true, true, false, false, false)
	proof["has_base_save_core_not_playing"] = state.source_sector_has_base_state(true, true, false, false, false).get("has_base") == true
	proof["has_base_no_save"] = state.source_sector_has_base_state(false, true, false, false, false).get("has_base") == false
	proof["has_base_no_core"] = state.source_sector_has_base_state(true, false, false, false, false).get("has_base") == false
	proof["has_base_game_over_this_sector"] = state.source_sector_has_base_state(true, true, true, true, true).get("has_base") == false
	proof["has_base_playing_not_game_over"] = state.source_sector_has_base_state(true, true, true, true, false).get("has_base") == true
	proof["has_base_game_over_other_sector"] = state.source_sector_has_base_state(true, true, true, false, true).get("has_base") == true
	proof["has_base_returns_bool"] = typeof(result.get("has_base")) == TYPE_BOOL
	proof["has_base_returns_one_key_envelope"] = result.size() == 1 and result.has("has_base")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorHasBaseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
