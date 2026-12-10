extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.hasEnemyBase() (N2673):
	# core/src/mindustry/type/Sector.java:144-146
	# Frame inputs are precomputed bools (see the register script);
	# the proof drives the pure function with synthetic frames.

	var result: Dictionary = state.source_sector_has_enemy_base_state(true, false, 0, false, false, false, false, false, false)
	proof["enemy_generated_no_preset_no_save"] = result.get("has_enemy_base") == true
	proof["enemy_preset_capture_wave_zero"] = state.source_sector_has_enemy_base_state(false, true, 0, false, false, false, false, false, false).get("has_enemy_base") == true
	proof["enemy_preset_capture_wave_positive"] = state.source_sector_has_enemy_base_state(false, true, 5, false, false, false, false, false, false).get("has_enemy_base") == false
	proof["enemy_generated_with_preset_wave_positive"] = state.source_sector_has_enemy_base_state(true, true, 5, false, false, false, false, false, false).get("has_enemy_base") == false
	proof["enemy_save_attack"] = state.source_sector_has_enemy_base_state(true, false, 0, true, true, true, false, false, false).get("has_enemy_base") == true
	proof["enemy_save_with_base_no_attack"] = state.source_sector_has_enemy_base_state(true, false, 0, true, false, true, false, false, false).get("has_enemy_base") == false
	proof["enemy_returns_bool"] = typeof(result.get("has_enemy_base")) == TYPE_BOOL
	proof["enemy_returns_one_key_envelope"] = result.size() == 1 and result.has("has_enemy_base")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorHasEnemyBaseProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
