extends Node

const state := preload("res://src/game/SourceSavesState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r0: Dictionary = state.source_saves_update_state(true, true, false, false, 1000, 3500, 10000, false, 500, false, false, 0.0, 1.0, 60, false, false, "")
	proof["upd_playtime_accumulates"] = r0.get("total_playtime") == 12500 and r0.get("last_timestamp") == 3500 and r0.get("planet_stats_playtime") == 500
	var r1: Dictionary = state.source_saves_update_state(true, true, false, false, 1000, 3500, 10000, true, 500, false, false, 0.0, 1.0, 60, false, false, "")
	proof["upd_campaign_stats_playtime"] = r1.get("planet_stats_playtime") == 3000
	var r2: Dictionary = state.source_saves_update_state(true, true, true, true, 1000, 3500, 10000, true, 500, false, false, 0.0, 1.0, 60, false, false, "")
	proof["upd_paused_dialog_blocks"] = r2.get("total_playtime") == 10000 and r2.get("last_timestamp") == 1000
	var r3: Dictionary = state.source_saves_update_state(true, true, false, false, 0, 3500, 10000, true, 500, false, false, 0.0, 1.0, 60, false, false, "")
	proof["upd_first_timestamp_no_change"] = r3.get("total_playtime") == 10000 and r3.get("last_timestamp") == 3500
	# autosave: time 3600 + delta 1 > 60*60 -> save, runTask, time 0, saving true
	var r4: Dictionary = state.source_saves_update_state(true, true, false, false, 0, 0, 0, false, 0, false, true, 3600.0, 1.0, 60, false, false, "")
	proof["upd_autosave_fires"] = r4.get("ops") == [["save"], ["run_task_saving_false", 3.0]] and r4.get("time") == 0.0 and r4.get("saving") == true
	# strict >: time exactly 3600 after delta -> no save, time kept
	var r5: Dictionary = state.source_saves_update_state(true, true, false, false, 0, 0, 0, false, 0, false, true, 3599.0, 1.0, 60, false, false, "")
	proof["upd_autosave_threshold_strict"] = r5.get("ops") == [] and r5.get("time") == 3600.0
	# disableSave: threshold passed but no save and time NOT reset
	var r6: Dictionary = state.source_saves_update_state(true, true, false, false, 0, 0, 0, false, 0, false, true, 3600.0, 1.0, 60, true, false, "")
	proof["upd_disable_save_keeps_time"] = r6.get("ops") == [] and r6.get("time") == 3601.0 and r6.get("saving") == false
	# save throws: log err, still runTask + time reset
	var r7: Dictionary = state.source_saves_update_state(true, true, false, false, 0, 0, 0, false, 0, false, true, 3600.0, 1.0, 60, false, true, "boom")
	proof["upd_save_throws_still_resets"] = r7.get("ops") == [["save"], ["log_err", "boom"], ["run_task_saving_false", 3.0]] and r7.get("time") == 0.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SavesUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
