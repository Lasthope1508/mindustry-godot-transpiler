extends Node

const state := preload("res://src/game/SourceSectorInfoState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _ready() -> void:
	var proof: Dictionary = {}

	var core_no_waves: Dictionary = state.source_sector_info_write_state(false, 10, 3, true, 0.1, true, false, true, false, 0, false, [], 0)
	proof["write_core_no_waves_forces_attack_zero"] = core_no_waves.get("attack") == true and core_no_waves.get("win_wave") == 0 and core_no_waves.get("rules_attack_mode") == true and core_no_waves.get("rules_win_wave") == 0
	var core_waves: Dictionary = state.source_sector_info_write_state(false, 10, 3, true, 60.0, true, true, true, false, 0, false, [], 0)
	proof["write_core_allow_waves_keeps_win"] = core_waves.get("attack") == true and core_waves.get("win_wave") == 10
	var infinite: Dictionary = state.source_sector_info_write_state(false, 0, 3, true, 60.0, false, true, true, false, 0, false, [], 0)
	proof["write_infinite_waves_adds_win_30"] = infinite.get("win_wave") == 30 and infinite.get("attack") == false
	var attack_no_win: Dictionary = state.source_sector_info_write_state(true, -1, 3, true, 60.0, false, true, true, false, 0, false, [], 0)
	proof["write_attack_no_win_unchanged"] = attack_no_win.get("win_wave") == -1 and attack_no_win.get("attack") == true
	var preset: Dictionary = state.source_sector_info_write_state(false, 10, 3, false, 60.0, false, false, true, true, 7, false, [], 0)
	proof["write_preset_capture_wave_overrides"] = preset.get("win_wave") == 7
	var preset_waves: Dictionary = state.source_sector_info_write_state(false, 10, 3, true, 60.0, false, true, true, true, 7, false, [], 0)
	proof["write_preset_ignored_when_waves_allowed"] = preset_waves.get("win_wave") == 10
	var entity: Dictionary = state.source_sector_info_write_state(false, 10, 3, true, 60.0, false, true, true, false, 0, true, [{"item": 0, "amount": 50}, {"item": 1, "amount": 0}, {"item": 2, "amount": -3}], 20)
	proof["write_entity_items_clamped_zero_skipped"] = entity.get("entity_items") == [{"item": 0, "amount": 20}, {"item": 2, "amount": 0}] and entity.get("entity_present") == true
	var no_entity: Dictionary = state.source_sector_info_write_state(false, 10, 5, false, 0.1, false, true, true, false, 0, false, [{"item": 0, "amount": 50}], 20)
	proof["write_no_entity_state_echo"] = no_entity.get("entity_present") == false and no_entity.get("entity_items") == [] and no_entity.get("state_wave") == 5 and no_entity.get("rules_waves") == false and no_entity.get("rules_wave_spacing") == PackedFloat32Array([0.1])[0] and no_entity.get("throws") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorInfoWriteProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
