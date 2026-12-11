extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isShielded() (N2673):
	# core/src/mindustry/type/Sector.java:125-127
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_is_shielded_state(true, 1, [false])
	proof["shielded_one_uncaptured"] = result.get("is_shielded") == true
	proof["shielded_second_uncaptured"] = state.source_sector_is_shielded_state(true, 2, [true, false]).get("is_shielded") == true
	proof["shielded_all_captured"] = state.source_sector_is_shielded_state(true, 2, [true, true]).get("is_shielded") == false
	proof["shielded_single_captured"] = state.source_sector_is_shielded_state(true, 1, [true]).get("is_shielded") == false
	proof["shielded_empty_size_gate"] = state.source_sector_is_shielded_state(true, 0, [false]).get("is_shielded") == false
	proof["shielded_no_preset"] = state.source_sector_is_shielded_state(false, 1, [false]).get("is_shielded") == false
	proof["shielded_returns_bool"] = typeof(result.get("is_shielded")) == TYPE_BOOL
	proof["shielded_returns_one_key_envelope"] = result.size() == 1 and result.has("is_shielded")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsShieldedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
