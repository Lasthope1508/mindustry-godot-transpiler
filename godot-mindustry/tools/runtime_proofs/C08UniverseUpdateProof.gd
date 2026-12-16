extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	# client: time block skipped entirely
	var r0: Dictionary = state.source_universe_update_state(true, 60.0, 0.5, 100.0, 7200.0, 10, false, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_client_skips_time"] = r0.get("ops") == [] and r0.get("seconds") == 10 and r0.get("second_counter") == 0.5 and r0.get("turn_counter") == 100.0
	# turn runs at >= duration and resets to 0 (not modulo)
	var r1: Dictionary = state.source_universe_update_state(false, 60.0, 0.0, 7199.0, 7200.0, 0, false, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_turn_runs_and_resets"] = r1.get("ops") == [["run_turn"], ["save"]] and r1.get("turn_counter") == 0.0
	# secondCounter 2.5 + 60/60 = 3.5 -> seconds += 3, counter %= 1 -> 0.5; seconds 8+3=11, 11%10==1 -> save
	var r2: Dictionary = state.source_universe_update_state(false, 60.0, 2.5, 0.0, 7200.0, 8, false, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_seconds_accumulate_and_save"] = r2.get("seconds") == 11 and r2.get("second_counter") == 0.5 and r2.get("ops") == [["save"]]
	# seconds 9+1=10, 10%10==0 -> no save
	var r3: Dictionary = state.source_universe_update_state(false, 60.0, 0.5, 0.0, 7200.0, 9, false, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_seconds_mod_ten_gate"] = r3.get("seconds") == 10 and r3.get("ops") == []
	# lighting: light 0.5 mapped 0..1 -> 0..1 alpha 0.5, ambient a = 0.5, lighting on
	var r4: Dictionary = state.source_universe_update_state(true, 0.0, 0.0, 0.0, 7200.0, 0, true, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, false)
	proof["upd_lighting_applied_alpha"] = r4.get("lighting_applied") == true and r4.get("alpha") == 0.5 and r4.get("ambient_a") == 0.5 and r4.get("lighting") == true
	# alpha clamped to 1 -> ambient a 0, lighting off (equal eps)
	var r5: Dictionary = state.source_universe_update_state(true, 0.0, 0.0, 0.0, 7200.0, 0, true, true, false, false, 2.0, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_lighting_alpha_one_disables"] = r5.get("alpha") == 1.0 and r5.get("ambient_a") == 0.0 and r5.get("lighting") == false
	# preset noLighting skips, ambient untouched
	var r6: Dictionary = state.source_universe_update_state(true, 0.0, 0.0, 0.0, 7200.0, 0, true, true, true, true, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_no_lighting_preset_skips"] = r6.get("lighting_applied") == false and r6.get("ambient_a") == 0.25 and r6.get("alpha") == null
	# no sector skips even with updateLighting
	var r7: Dictionary = state.source_universe_update_state(true, 0.0, 0.0, 0.0, 7200.0, 0, false, true, false, false, 0.5, 0.0, 1.0, 0.0, 1.0, 0.25, true)
	proof["upd_no_sector_skips_lighting"] = r7.get("lighting_applied") == false and r7.get("ambient_a") == 0.25

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
