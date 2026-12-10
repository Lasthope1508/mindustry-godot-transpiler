extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isBeingPlayed() (N2672):
	# core/src/mindustry/type/Sector.java:148-151
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_is_being_played_state(true, true, false, false)
	var again: Dictionary = state.source_sector_is_being_played_state(true, true, false, false)
	proof["being_played_all_conditions"] = state.source_sector_is_being_played_state(true, true, false, false).get("is_being_played") == true
	proof["being_played_not_game"] = state.source_sector_is_being_played_state(false, true, false, false).get("is_being_played") == false
	proof["being_played_other_sector"] = state.source_sector_is_being_played_state(true, false, false, false).get("is_being_played") == false
	proof["being_played_game_over"] = state.source_sector_is_being_played_state(true, true, true, false).get("is_being_played") == false
	proof["being_played_client"] = state.source_sector_is_being_played_state(true, true, false, true).get("is_being_played") == false
	proof["being_played_returns_bool"] = typeof(result.get("is_being_played")) == TYPE_BOOL
	proof["being_played_returns_one_key_envelope"] = result.size() == 1 and result.has("is_being_played")
	proof["being_played_deterministic"] = again == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsBeingPlayedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
