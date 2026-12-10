extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isAttacked() (N2672):
	# core/src/mindustry/type/Sector.java:129-132
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_is_attacked_state(true, true, false, false, true, false, false, false, false, false)
	proof["attacked_played_waves"] = state.source_sector_is_attacked_state(true, true, false, false, true, false, false, false, false, false).get("is_attacked") == true
	proof["attacked_played_attack_mode"] = state.source_sector_is_attacked_state(true, true, false, false, false, true, false, false, false, false).get("is_attacked") == true
	proof["attacked_played_quiet_ignores_save"] = state.source_sector_is_attacked_state(true, true, false, false, false, false, true, true, true, true).get("is_attacked") == false
	proof["attacked_unplayed_save_waves_core"] = state.source_sector_is_attacked_state(false, false, false, false, false, false, true, true, false, true).get("is_attacked") == true
	proof["attacked_unplayed_no_core"] = state.source_sector_is_attacked_state(false, false, false, false, false, false, true, true, true, false).get("is_attacked") == false
	proof["attacked_unplayed_no_save"] = state.source_sector_is_attacked_state(false, false, false, false, false, false, false, true, true, true).get("is_attacked") == false
	proof["attacked_returns_bool"] = typeof(result.get("is_attacked")) == TYPE_BOOL
	proof["attacked_returns_one_key_envelope"] = result.size() == 1 and result.has("is_attacked")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsAttackedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
