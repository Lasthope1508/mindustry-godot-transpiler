extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isCaptured() (N2672):
	# core/src/mindustry/type/Sector.java:181-184
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_is_captured_state(false, false, false, false, false, false, true, false, false)
	proof["captured_played_quiet"] = state.source_sector_is_captured_state(true, true, false, false, false, false, false, false, false).get("is_captured") == true
	proof["captured_played_waves_not_captured"] = state.source_sector_is_captured_state(true, true, false, false, true, false, true, false, false).get("is_captured") == false
	proof["captured_played_attack_mode_not_captured"] = state.source_sector_is_captured_state(true, true, false, false, false, true, true, false, false).get("is_captured") == false
	proof["captured_unplayed_save_quiet"] = state.source_sector_is_captured_state(false, false, false, false, false, false, true, false, false).get("is_captured") == true
	proof["captured_unplayed_info_waves"] = state.source_sector_is_captured_state(false, false, false, false, false, false, true, true, false).get("is_captured") == false
	proof["captured_unplayed_no_save"] = state.source_sector_is_captured_state(false, false, false, false, false, false, false, false, false).get("is_captured") == false
	proof["captured_returns_bool"] = typeof(result.get("is_captured")) == TYPE_BOOL
	proof["captured_returns_one_key_envelope"] = result.size() == 1 and result.has("is_captured")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsCapturedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
