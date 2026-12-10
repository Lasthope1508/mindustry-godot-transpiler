extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.isFrozen() (N2672):
	# core/src/mindustry/type/Sector.java:139-141
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_is_frozen_state(false, false, false, false, false, false, true, true, false, true)
	proof["frozen_attacked_unplayed"] = state.source_sector_is_frozen_state(false, false, false, false, false, false, true, true, false, true).get("is_frozen") == true
	proof["frozen_played_attacked_not_frozen"] = state.source_sector_is_frozen_state(true, true, false, false, true, false, false, false, false, false).get("is_frozen") == false
	proof["frozen_not_attacked_not_frozen"] = state.source_sector_is_frozen_state(false, false, false, false, false, false, false, true, true, true).get("is_frozen") == false
	proof["frozen_played_quiet_not_frozen"] = state.source_sector_is_frozen_state(true, true, false, false, false, false, true, true, true, true).get("is_frozen") == false
	proof["frozen_attack_info_unplayed"] = state.source_sector_is_frozen_state(false, false, false, false, false, false, true, false, true, true).get("is_frozen") == true
	proof["frozen_no_core_not_frozen"] = state.source_sector_is_frozen_state(false, false, false, false, false, false, true, true, true, false).get("is_frozen") == false
	proof["frozen_returns_bool"] = typeof(result.get("is_frozen")) == TYPE_BOOL
	proof["frozen_returns_one_key_envelope"] = result.size() == 1 and result.has("is_frozen")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorIsFrozenProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
