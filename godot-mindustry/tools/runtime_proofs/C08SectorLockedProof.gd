extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.locked() (N2673):
	# core/src/mindustry/type/Sector.java:190-192
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_locked_state(false, false, false, false, false, false, false)
	proof["locked_neither"] = result.get("locked") == true
	proof["locked_has_base"] = state.source_sector_locked_state(true, true, false, false, false, false, false).get("locked") == false
	proof["locked_preset_always"] = state.source_sector_locked_state(false, false, false, false, false, true, true).get("locked") == false
	proof["locked_preset_not_always"] = state.source_sector_locked_state(false, false, false, false, false, true, false).get("locked") == true
	proof["locked_game_over_no_preset"] = state.source_sector_locked_state(true, true, true, true, true, false, false).get("locked") == true
	proof["locked_game_over_preset_always"] = state.source_sector_locked_state(true, true, true, true, true, true, true).get("locked") == false
	proof["locked_returns_bool"] = typeof(result.get("locked")) == TYPE_BOOL
	proof["locked_returns_one_key_envelope"] = result.size() == 1 and result.has("locked")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorLockedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
